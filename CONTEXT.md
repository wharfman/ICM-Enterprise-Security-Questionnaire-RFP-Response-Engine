# Task Routing

## Starting a Run

Collect these per-deal details before stage 01:

1. Client name. Derive the client slug (lowercase-with-hyphens, for example `acme-corp`).
2. Questionnaire type (security questionnaire, RFP, or both) and framework if named (SOC 2, ISO 27001, CAIQ, SIG, custom).
3. Due date.
4. The questionnaire file, saved to `stages/01-intake/input/` with the client slug in its name.

## Task Map

| Task | Stage | Contract |
|------|-------|----------|
| Parse a new questionnaire | 01-intake | stages/01-intake/CONTEXT.md |
| Find evidence for questions | 02-retrieval | stages/02-retrieval/CONTEXT.md |
| Draft answers | 03-drafting | stages/03-drafting/CONTEXT.md |
| Check answers and flag edge cases | 04-compliance-review | stages/04-compliance-review/CONTEXT.md |
| Build the final response | 05-assembly | stages/05-assembly/CONTEXT.md |

## Pipeline

```
01-intake -> [review] -> 02-retrieval -> [review] -> 03-drafting -> [review]
  -> 04-compliance-review -> [legal/security decide flags] -> 05-assembly
```

Run one stage at a time. After each stage, stop and let the human review or edit the output. The next stage reads whatever is in the previous `output/` folder, including human edits.
