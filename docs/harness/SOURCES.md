# Sources and design choices

- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/)
  (February 11, 2026): informs the small navigation entrypoint, repository knowledge
  map, and mechanically checked architecture boundaries.
- [Anthropic: Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps)
  (March 24, 2026): informs bounded feedback cycles, explicit evaluation, structured
  handoff, and reevaluating workflow overhead as model capabilities change.
- User-provided HE_CLAUDE_1.pdf and HE_Book_2.pdf: original portable guide's basis
  for policy, recovery, state ownership, and verification.

This starter is an original adaptation. Its limits are conservative configurable examples,
not vendor recommendations. No particular SDK, model version, product architecture,
performance improvement, or autonomous-completion guarantee is implied.

## Transcript-informed task workflow

User-provided `aie-harness-engineering.json` contains 69 timestamped transcript
segments, ending at 46:01, attributed in its introduction to Ryan Lopopolo.
It is reference material, not executable configuration or current product documentation.
This starter adapts these practical themes (timestamps are segment start times):

- 08:07-10:09: make project quality expectations explicit and reusable.
- 11:21-14:45: refresh relevant guidance through checks and actionable diagnostics.
- 17:03: connect features, user journeys, QA, and evidence.
- 25:08: surface detailed guidance when it becomes relevant.
- 32:35: continue authorized work without repeated prompts to proceed.
- 37:53-38:53: move recurring review lessons into shared documentation and checks.
- 43:35-44:46: include delivery, observability, and operational work when in scope.

The transcript's broad capability, cost, and autonomy claims are speaker viewpoints,
not guarantees adopted here. No paid model run or comparative efficiency experiment
was performed to validate this starter. The source transcript is not redistributed.

Related reference: Ryan Lopopolo, [Harness Engineering](https://github.com/lopopolo/harness-engineering/tree/trunk),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The FEEDBACK worksheet is
an attributed adaptation of its improvement/evaluation guidance. Local task contracts
and authority remain controlling. Linked third-party source material retains its own terms.
