# eval-flake-finder

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check eval-flake-finder`. This repository is archived.

Spot flaky LLM eval cases from repeated run notes.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `pass-fail-mix` | high | Case has mixed pass/fail outcomes | Inspect nondeterminism, judge criteria, and retrieval state |
| `high-variance` | medium | Score variance is high | Increase repetitions or stabilize inputs |
| `judge-disagreement` | low | Judges disagree | Review rubric and adjudicate borderline cases |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/eval-flake-finder.git
cd eval-flake-finder
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
case auth-17 pass fail pass variance high judge disagreement
```

```bash
eval-flake-finder examples/sample.txt
```

```text
# eval-flake-finder report

- risk level: **high**
- score: `9`
- records scanned: `1`

## Findings

- **high** `pass-fail-mix` in `line:1`: case has mixed pass/fail outcomes
  - next: Inspect nondeterminism, judge criteria, and retrieval state.
- **medium** `high-variance` in `line:1`: score variance is high
  - next: Increase repetitions or stabilize inputs.
- **low** `judge-disagreement` in `line:1`: judges disagree
  - next: Review rubric and adjudicate borderline cases.
```

A record that passes every check looks like this:

```text
case auth-17 pass pass pass variance low judge stable
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/eval_flake_finder/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
