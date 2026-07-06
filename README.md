# Eval Flake Finder

Spot flaky LLM eval cases from repeated run notes.

## First impression

![Eval Flake Finder cover](assets/readme-cover.svg)

When this tool reports something, I want the finding to be boringly explicit: what matched, how severe it is, and what a reviewer should clean up.

## Tripwires

- `pass-fail-mix` (high): case has mixed pass/fail outcomes. Fix: Inspect nondeterminism, judge criteria, and retrieval state..
- `high-variance` (medium): score variance is high. Fix: Increase repetitions or stabilize inputs..
- `judge-disagreement` (low): judges disagree. Fix: Review rubric and adjudicate borderline cases..

## Runbook

```bash
git clone https://github.com/mertefekurt/eval-flake-finder.git
cd eval-flake-finder
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Then:

```bash
eval-flake-finder examples/sample.txt
eval-flake-finder examples/sample.txt --json
```

## Development note

The policy lives in `rules.py`; parsing and rendering stay separate so the rule list is easy to audit.
