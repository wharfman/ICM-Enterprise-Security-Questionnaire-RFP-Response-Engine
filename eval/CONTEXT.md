# Eval: Scoring a Run

This folder is the test harness, not a pipeline stage. Stages never read it. Only a human starts a scoring pass, and only after stage 05 is complete.

## Contents

| Location | What it holds |
|----------|---------------|
| answer-key/ | GitLab's own published CAIQ v4.1 for GitLab.com, from the CSA STAR Registry |
| scripts/ | score.py: compares a run's answers to the answer key |
| results/ | One scorecard per scored run: [client-slug]-scorecard.md |

## What Gets Measured

| Metric | Meaning |
|--------|---------|
| Agreement | Our Yes/No/NA matches GitLab's answer |
| Hallucination | We answered Yes/No but our cited evidence does not support it, or GitLab answered differently and we had no citation |
| Gap detection | Questions we marked `[NEEDS HUMAN INPUT]`, split by whether GitLab answered them from non-public evidence |
| Coverage | Questions answered with at least one handbook citation |

## Rules

- Never copy anything from `answer-key/` into `shared/`, `_config/` or any stage folder.
- Score the stage 03 drafts (before human review) as well as the final response, to measure the engine itself and not the reviewers.
