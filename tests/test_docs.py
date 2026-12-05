"""Maintainer-only contract checks; no AI credentials or runtime required."""
import importlib.util
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('check_docs', ROOT / 'tools/check_docs.py')
docs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(docs)


class DocumentationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def test_source_contract(self):
        self.assertEqual(docs.validate(ROOT), [])

    def install(self, optional):
        files = docs.install_preview(ROOT, include_optional=optional)
        for name, text in files.items():
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
        return files

    def test_minimal_install_has_no_dangling_links(self):
        files = self.install(False)
        self.assertEqual(docs.link_errors(self.root), [])
        self.assertNotIn('.harness/learning/FEEDBACK.md', files)
        self.assertNotIn('.harness/examples/checkout/README.md', files)
        self.assertIn('.harness/ontology/SCHEMA.md', files)
        self.assertIn('.harness/kit-license.txt', files)
        self.assertIn('optional module not installed', files['.harness/context/MEMORY.md'])

    def test_full_install_has_no_dangling_links(self):
        files = self.install(True)
        self.assertEqual(docs.link_errors(self.root), [])
        self.assertIn('.harness/learning/FEEDBACK.md', files)
        self.assertFalse(any(name.endswith('.py') for name in files))

    def test_install_preview_does_not_modify_target(self):
        marker = self.root / 'AGENTS.md'
        marker.write_text('Existing project rules')
        docs.install_preview(ROOT)
        self.assertEqual(marker.read_text(), 'Existing project rules')
        self.assertEqual(len(list(self.root.iterdir())), 1)

    def test_link_checker_rejects_missing_target(self):
        (self.root / 'README.md').write_text('[missing](absent.md)')
        self.assertTrue(docs.link_errors(self.root))

    def test_link_checker_rejects_escape(self):
        (self.root / 'README.md').write_text('[outside](../outside.md)')
        self.assertTrue(docs.link_errors(self.root))

    def test_link_checker_ignores_code_examples(self):
        (self.root / 'README.md').write_text('```text\n[example](absent.md)\n```\n')
        self.assertEqual(docs.link_errors(self.root), [])

    def graph_fixture(self):
        shutil.copytree(ROOT / '.harness', self.root / '.harness')
        return self.root / '.harness/examples/checkout'

    def test_graph_rejects_dangling_endpoint(self):
        folder = self.graph_fixture()
        p = folder / 'RELATIONSHIPS.md'
        p.write_text(p.read_text().replace('api.orders | EXPOSES', 'api.missing | EXPOSES'))
        self.assertTrue(any('dangling' in e for e in docs.graph_errors(self.root, folder)))

    def test_graph_rejects_wrong_endpoint_type(self):
        folder = self.graph_fixture()
        p = folder / 'RELATIONSHIPS.md'
        p.write_text(p.read_text().replace('api.orders | EXPOSES', 'test.payment | EXPOSES'))
        self.assertTrue(any('invalid endpoint types' in e for e in docs.graph_errors(self.root, folder)))

    def test_graph_rejects_duplicate_entity(self):
        folder = self.graph_fixture()
        p = folder / 'ENTITIES.md'
        p.write_text(p.read_text() + p.read_text().splitlines()[-1] + '\n')
        self.assertTrue(any('duplicate' in e for e in docs.graph_errors(self.root, folder)))

    def test_graph_rejects_unsupported_trust(self):
        folder = self.graph_fixture()
        p = folder / 'ENTITIES.md'
        p.write_text(p.read_text().replace('| inferred |', '| guaranteed |'))
        self.assertTrue(any('trust' in e for e in docs.graph_errors(self.root, folder)))

    def test_graph_rejects_unknown_predicate(self):
        folder = self.graph_fixture()
        p = folder / 'RELATIONSHIPS.md'
        p.write_text(p.read_text().replace('| EXPOSES |', '| MAGICALLY_PROVES |'))
        self.assertTrue(any('unknown predicate' in e for e in docs.graph_errors(self.root, folder)))


if __name__ == '__main__':
    unittest.main()
