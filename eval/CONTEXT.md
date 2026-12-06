# Eval: Scoring a Run

This folder is the test harness, not a pipeline stage. Stages never read it. Only a human starts a scoring pass. The scorer is `_tools/score.py`.

## Contents

| Location | What it holds |
|----------|---------------|
| answer-key/ | GitLab's own published CAIQ v4.1 for GitLab.com (not committed; see answer-key/CONTEXT.md) |
| results/ | One scorecard per scored file: [answers-file-stem]-scorecard.md |

## How to Score

From the workspace root:

1. Engine only (before human review): combine the stage 03 drafts, then score them.
   `cat stages/03_drafting/output/[client-slug]-*-draft-answers.md > eval/results/[client-slug]-all-drafts.md`
   `python _tools/score.py eval/results/[client-slug]-all-drafts.md`
2. Final response: `python _tools/score.py stages/05_assembly/output/[client-slug]-final-response.md`

## What Gets Measured (in order of importance)

| Metric | Meaning |
|--------|---------|
| Unsupported answers | Answered with no citation. Target: 0 |
| Disagreements | Our Yes/No/NA differs from GitLab's. Each one is listed for a human to check |
| Gaps split by key evidence | `[NEEDS HUMAN INPUT]` where GitLab cites a public page (possible miss) vs nothing public (expected) |
| Answered where GitLab cites nothing public | Our answers that the public record cannot confirm. Verify these citations first |
| Agreement | Shown beside an always-Yes baseline (GitLab answered Yes to 260 of 283, so raw agreement flatters) |

## Rules

- Never copy anything from `answer-key/` into `_shared/`, `_templates/` or any stage folder.
- A disagreement is not proof of error: GitLab may answer from non-public evidence. Read the cited evidence before judging.
