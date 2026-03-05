# claude-code-lite

A minimal coding agent runtime that starts simple and scales with clear constraints.

## Project layout

- `core/`: agent loop and runtime primitives
- `tools/`: tool registry and built-in tools
- `tests/`: behavior tests
- `docs/`: design notes and milestones

## Milestones

- `v0`: minimal observe-plan-act-update loop
- `v1`: scheduler, retries, planning strategies, evaluation hooks

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest
```
