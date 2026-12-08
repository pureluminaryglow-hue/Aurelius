# AURELIUS OS
**One intake. Many specialist brains. Human judgement first.**

Aurelius is a community-driven project welcoming contributors.

A model-independent, open-source prompt and Agent Skills framework for turning brain dumps, ideas and information into research, decisions and verified action. Designed to support nonlinear thinking without requiring a diagnosis or a particular cognitive style.

## Start in minutes
- Any chat model: copy `prompts/MASTER.md` into a new conversation or supported instruction/project field. Ask it to initialise with a capability audit.
- Agent Skills-compatible clients: import the `skills/` folders using the client's documented mechanism. Each directory has a `SKILL.md` with portable metadata and instructions. Activate `aurelius-core` explicitly or place its instructions in the client’s persistent project instructions if supported; skills may load on demand, not automatically on every turn.
- To stage files into an explicitly chosen skills directory: `python scripts/install.py /path/to/skills --apply`. Omit `--apply` for dry-run. Existing directories are never overwritten.

The [Agent Skills specification](https://agentskills.io/specification) is the format target. See [compatibility](docs/COMPATIBILITY.md), [architecture](docs/ARCHITECTURE.md) and [evaluation scenarios](tests/SCENARIOS.md).

## What's included
- One intake/orchestration skill and twelve independent specialist instruction packs.
- A standalone universal prompt for hosts without native skills.
- Portable JSON knowledge template, capability audit, evaluation scenarios, safe local installer and structural validation script.
- Contribution guide and defensive security policy.

This first release is a prompt/skills toolkit, not a deployed multi-agent runtime. Real independent agents, persistence, scheduled research and security scanning require actual host capabilities or a separate authorised orchestration layer. No code is downloaded or executed by installing the instruction files. No accounts, credentials, private workplace records or personal data are included.

## Validate
`python scripts/validate.py`

## Roadmap
1. Test instructions on several providers and publish reproducible results.
2. Implement opt-in provider adapters and a local knowledge store.
3. Add an auditable multi-agent runner, explicit tool permissions and cost limits.
4. Add authorised scheduled learning and security checks; test rollback and recovery.
5. Build an optional dashboard and community skill registry.

## Contributing
Open an issue or pull request with evidence and a reproducible evaluation. See CONTRIBUTING.md and SECURITY.md. License: Apache-2.0. No affiliation with any AI provider is implied.
