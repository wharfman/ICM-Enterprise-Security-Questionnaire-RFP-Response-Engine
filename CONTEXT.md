# Task Routing

## Before the First Run

1. `pip install -r requirements.txt`
2. `python setup/scripts/ingest_handbook.py` (rebuilds `shared/policies/gitlab-handbook/`)

## Starting a Run

Collect these per-deal details before stage 01:

1. Client name. Derive the client slug (lowercase-with-hyphens, for example `acme-corp`).
2. Questionnaire type (security questionnaire, RFP, or both) and framework if named (CAIQ v4.1, SIG, custom).
3. Due date.
4. The questionnaire file, saved to `stages/01-intake/input/` with the client slug in its name.

## Task Map

| Task | Stage | Contract |
|------|-------|----------|
| Parse and batch a new questionnaire | 01-intake | stages/01-intake/CONTEXT.md |
| Find evidence for one batch | 02-evidence-lookup | stages/02-evidence-lookup/CONTEXT.md |
| Draft answers for one batch | 03-drafting | stages/03-drafting/CONTEXT.md |
| Check one batch, then merge flags | 04-compliance-review | stages/04-compliance-review/CONTEXT.md |
| Build the final response | 05-assembly | stages/05-assembly/CONTEXT.md |

## Pipeline

```
01-intake (all questions -> domain batches) -> [review]
  for each batch: 02-evidence-lookup -> [review] -> 03-drafting -> [review] -> 04 check
  04 merge -> one review-flags file -> [legal/security decide] -> 05-assembly
```

Run one stage, on one batch, per session. After each stage, stop and let the human review or edit the output. The next stage reads whatever is in the previous `output/` folder, including human edits.
