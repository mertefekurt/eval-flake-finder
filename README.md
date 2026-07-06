# Eval Flake Finder

![Eval Flake Finder cover](assets/readme-cover.svg)

This repository turns a tiny plain text into reviewable signals for evaluation work.

## Code trail

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
```

## Review notes

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `pass-fail-mix` | high | case has mixed pass/fail outcomes | Inspect nondeterminism, judge criteria, and retrieval state. |
| `high-variance` | medium | score variance is high | Increase repetitions or stabilize inputs. |
| `judge-disagreement` | low | judges disagree | Review rubric and adjudicate borderline cases. |

## Finding map

![Workflow diagram](assets/readme-diagram.svg)

## Command path

```bash
git clone https://github.com/mertefekurt/eval-flake-finder.git
cd eval-flake-finder
python -m pip install -e ".[dev]"
eval-flake-finder examples/sample.txt
```
