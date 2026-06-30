from __future__ import annotations

from eval_flake_finder.models import Rule

PROJECT_NAME = 'eval-flake-finder'
SUMMARY = 'Spot flaky LLM eval cases from repeated run notes.'
SAMPLE_RISK = 'case auth-17 pass fail pass variance high judge disagreement'
SAMPLE_CLEAN = 'case auth-17 pass pass pass variance low judge stable'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "endpoint", "service", "job", "route", "event")

RULES = (
    Rule(
        code='pass-fail-mix',
        severity='high',
        pattern='\\bpass\\b.{0,40}\\bfail\\b|\\bfail\\b.{0,40}\\bpass\\b',
        message='case has mixed pass/fail outcomes',
        recommendation='Inspect nondeterminism, judge criteria, and retrieval state.',
    ),
    Rule(
        code='high-variance',
        severity='medium',
        pattern='\\bvariance\\s*high\\b',
        message='score variance is high',
        recommendation='Increase repetitions or stabilize inputs.',
    ),
    Rule(
        code='judge-disagreement',
        severity='low',
        pattern='\\bjudge disagreement\\b',
        message='judges disagree',
        recommendation='Review rubric and adjudicate borderline cases.',
    ),
)
