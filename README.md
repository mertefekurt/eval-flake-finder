<p align="center">
  <img src="assets/readme-cover.svg" alt="Eval Flake Finder cover" width="100%" />
</p>

# Eval Flake Finder

![stack](https://img.shields.io/badge/stack-Python-0891b2?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-b45309?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-be185d?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-4b5563?style=flat-square)

Spot flaky LLM eval cases from repeated run notes.

## Why it exists

Small review tasks are easy to skip when the signal lives in notes, spreadsheets, or loosely formatted exports. `eval-flake-finder` turns those checks into a repeatable command with plain findings and CI-friendly exit codes.

## Quick run

```bash
python -m pip install -e ".[dev]"
eval-flake-finder examples/sample.txt
eval-flake-finder examples/sample.txt --json --fail-on medium
```

## Rule set

| Rule | Severity | What it catches |
| --- | --- | --- |
| `pass-fail-mix` | high | case has mixed pass/fail outcomes |
| `high-variance` | medium | score variance is high |
| `judge-disagreement` | low | judges disagree |

## Input

The reader accepts plain text, JSON, JSONL, and CSV. That keeps it useful for hand-written notes, review exports, and small automation jobs.

## Sample risky input

```text
case auth-17 pass fail pass variance high judge disagreement
```

## Development

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m eval_flake_finder --help
```

`cli.py` handles arguments, `core.py` reads and evaluates records, and `rules.py` keeps the Eval Flake Finder policy easy to review.
