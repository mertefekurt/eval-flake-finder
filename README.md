# eval-flake-finder

**Decision Record.** Spot flaky LLM eval cases from repeated run notes.

## Status

Eval suites lose trust when cases pass and fail randomly. This CLI scans run summaries for instability signals.

## Problem

`eval-flake-finder` accepts evaluation run notes, CSV export, or JSONL text in text, JSON, JSONL, or CSV form.

## Decision

```bash
python -m pip install -e ".[dev]"
eval-flake-finder examples/sample.txt
eval-flake-finder examples/sample.txt --json --fail-on medium
```

## Consequences

| Rule | Severity | Meaning |
|---|---:|---|
| `pass-fail-mix` | high | case has mixed pass/fail outcomes |
| `high-variance` | medium | score variance is high |
| `judge-disagreement` | low | judges disagree |

## Validation

```bash
ruff check .
pytest
python -m eval_flake_finder --help
```

License: MIT

### Example Input

```text
case auth-17 pass fail pass variance high judge disagreement
```

### Architecture

`cli.py` reads files, `core.py` evaluates records, and `rules.py` keeps the eval-flake-finder policy surface explicit.
