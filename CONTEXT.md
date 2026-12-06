# Security Questionnaire & RFP Response Engine - the pipeline

The flow in one line: parse the questionnaire, find the evidence, draft from it, flag what is uncertain, assemble what people decided.

| Stage | Job |
|-------|-----|
| 01_intake | Parse and batch the questionnaire |
| 02_evidence-lookup | Find evidence, one domain batch |
| 03_drafting | Draft answers from evidence only |
| 04_compliance-review | Flag edge cases for reviewers |
| 05_assembly | Apply decisions, build the response |

Each stage's own `CONTEXT.md` holds its inputs, outputs and check.

Factory (stable, every run): `_shared/{rules.md, voice.md, definition-of-done.md, company-profile.md, review-rules.md}`, `_shared/policies/`, `_shared/frameworks/`

Product (new each run): each stage's `output/`, named by client slug

A stage is complete for a client (or batch) when its `output/` holds that artifact and its check file's first line says `pass`. A placeholder that only keeps the empty folder in git does not count.
