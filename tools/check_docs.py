#!/usr/bin/env python3
"""Optional maintainer checks. This is not the kit's installer or agent runtime."""
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

LINK = re.compile(r'\[[^\]]*\]\(([^\s)]+)\)')
TRUST = {'observed', 'inferred', 'reviewed', 'stale', 'unknown'}
ID = re.compile(r'^[a-z][a-z0-9_-]*(?:\.[a-z0-9_-]+)+$')


def prose(text):
    return re.sub(r'^```[^\n]*\n.*?^```[^\n]*$', '', text, flags=re.M | re.S)


def target_path(source, target):
    url = urlsplit(target)
    if url.scheme or url.netloc or not url.path:
        return None
    return (source.parent / unquote(url.path)).resolve()


def link_errors(root):
    root = root.resolve()
    errors = []
    for p in root.rglob('*.md'):
        if any(part in {'.git', 'output', '__pycache__'} for part in p.relative_to(root).parts):
            continue
        for match in LINK.finditer(prose(p.read_text(encoding='utf-8'))):
            target = target_path(p, match.group(1))
            if target is not None and (not target.is_relative_to(root) or not target.exists()):
                errors.append(f'{p.relative_to(root)}: unresolved local link {match.group(1)}')
    return errors


def table(path):
    header, rows = None, []
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line.startswith('|'):
            continue
        cells = [x.strip() for x in line.strip('|').split('|')]
        if header is None:
            header = cells
        elif all(re.fullmatch(r':?-+:?', c) for c in cells):
            continue
        else:
            if len(cells) != len(header):
                raise ValueError(f'{path}: table column mismatch')
            rows.append(dict(zip(header, cells)))
    return rows


def schema(root):
    p = root / '.harness/ontology/SCHEMA.md'
    text = p.read_text(encoding='utf-8')
    types = re.search(r'Types: (.*?)\. Add a type', text, re.S)
    if not types:
        raise ValueError('Ontology type declaration missing')
    allowed = {x.strip() for x in types.group(1).replace('\n', ' ').split(',')}
    rules = {r['Predicate']: (set(r['Source types'].split(', ')), set(r['Target types'].split(', '))) for r in table(p)}
    return allowed, rules


def graph_errors(root, folder):
    types, rules = schema(root)
    errors, entities, edge_ids = [], {}, set()
    for row in table(folder / 'ENTITIES.md'):
        key = row['ID']
        if not ID.fullmatch(key) or key in entities:
            errors.append(f'{folder.name}: duplicate or invalid entity ID {key}')
        entities[key] = row['Type']
        if row['Type'] not in types:
            errors.append(f'{folder.name}: unknown entity type {row["Type"]}')
        if row['Trust'] not in TRUST or not row['Source'] or not row['Evidence'] or not row['Last checked']:
            errors.append(f'{folder.name}: missing provenance or invalid trust for {key}')
    for row in table(folder / 'RELATIONSHIPS.md'):
        key, source, predicate, target = row['ID'], row['Source ID'], row['Predicate'], row['Target ID']
        if not ID.fullmatch(key) or key in edge_ids:
            errors.append(f'{folder.name}: duplicate or invalid edge ID {key}')
        edge_ids.add(key)
        if source not in entities or target not in entities:
            errors.append(f'{folder.name}: dangling endpoint for {key}')
        elif predicate not in rules:
            errors.append(f'{folder.name}: unknown predicate {predicate}')
        else:
            src_types, dst_types = rules[predicate]
            if entities[source] not in src_types or entities[target] not in dst_types:
                errors.append(f'{folder.name}: invalid endpoint types for {key}')
        if row['Trust'] not in TRUST or not row['Source evidence'] or not row['Last checked']:
            errors.append(f'{folder.name}: missing provenance or invalid trust for {key}')
    return errors


def install_preview(root, include_optional=False):
    """In-memory simulation of SETUP's path mapping, not an executable installer."""
    root = root.resolve()
    config = json.loads((root / 'kit.json').read_text())
    paths = {p.relative_to(root).as_posix(): p for p in (root / '.harness').rglob('*.md')}
    paths.update({name: root / name for name in config['root_files']})
    optional = set(config['optional_files'])
    optional.update(name for name in paths if any(name.startswith(d + '/') for d in config['optional_directories']))
    selected = set(paths) if include_optional else set(paths) - optional
    result = {}
    for name in sorted(selected):
        text = paths[name].read_text(encoding='utf-8')
        if not include_optional:
            def replace(match):
                dest = target_path(paths[name], match.group(1))
                if dest and dest.is_relative_to(root) and dest.relative_to(root).as_posix() in optional:
                    return '(optional module not installed)'
                return match.group(0)
            text = LINK.sub(replace, text)
        result[name] = text
    for source, dest in config['notice_copies'].items():
        result[dest] = (root / source).read_text(encoding='utf-8')
    return result


def validate(root):
    errors = link_errors(root)
    for folder in [root / '.harness/ontology', root / '.harness/examples/checkout']:
        errors.extend(graph_errors(root, folder))
    config = json.loads((root / 'kit.json').read_text())
    if config.get('runtime_required') is not False or config.get('mode') != 'instruction-first':
        errors.append('The core must be instruction-first without a required runtime')
    for name, cap in [('AGENTS.md', 50), ('CLAUDE.md', 30), ('.harness/START.md', 60)]:
        if len((root / name).read_text().splitlines()) > cap:
            errors.append(f'{name}: navigation entrypoint exceeds {cap} lines')
    for p in (root / '.harness').rglob('*'):
        if p.is_file() and p.suffix != '.md':
            errors.append(f'Non-Markdown runtime asset in core library: {p}')
    return errors


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    try:
        errors = validate(root)
    except (KeyError, ValueError, OSError) as e:
        errors = [str(e)]
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        sys.exit(1)
    print('Documentation links, entrypoint budgets, instruction-only library, and graph structure passed.')
    print('This does not certify ontology meaning or agent-task effectiveness.')
