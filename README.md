# Agent Checkpoint Integrity Validator

**GOVIND AI LABS — Govind Singh Kushwah**

Validate fictional workflow checkpoint chains using sequence numbers, SHA-256 links and canonical JSON payload digests; detect missing or altered records.

## Quick start

Python 3.10+; no external packages or network calls.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Example input and output

See `examples/input.json` and `examples/output.json`. The CLI reads a JSON file and emits JSON; malformed input exits 2.

## Verified execution

7 local unit tests passed; CLI output matched the expected synthetic example. Malformed JSON exits 2. Remote CI not yet run. See TEST_REPORT.txt.

## Scope and limitations

Offline educational utility using fictional input only. Not a production service, autonomous AI agent or live integration. No external service access, candidate decisions or real data. The checkpoint checker, where applicable, detects inconsistency rather than authenticating logs; lexical patterns and identifiers are not comprehensive privacy or identity guarantees.

## Research context and attribution

- [Ancastal/AI-Recruitment-Agent](https://github.com/Ancastal/AI-Recruitment-Agent) — root license metadata: MIT.
- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) — root license metadata: MIT.
- [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) — root license metadata: MIT.
- [microsoft/autogen](https://github.com/microsoft/autogen) — root license metadata: CC-BY-4.0.
- [ahmedeltaher/Talent-Acquisition-Agent](https://github.com/ahmedeltaher/Talent-Acquisition-Agent) — root license metadata: Apache-2.0.

Independently written with AI assistance; no upstream source code, models, data or assets copied or bundled. Upstream licenses remain with their respective owners. Original contribution: MIT, as authorized by the repository owner.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
