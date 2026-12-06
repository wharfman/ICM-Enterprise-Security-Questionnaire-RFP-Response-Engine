# 03_drafting - draft answers from evidence

One job: write answers for one domain batch using only its evidence file.

## Inputs

- Working (this run): `../02_evidence-lookup/output/[client-slug]-[domain-slug]-evidence.md` (the only allowed facts)
- Working (this run): `../01_intake/output/batches/[client-slug]-[domain-slug].md` (answer values and limits in its header)
- Reference (every run): `../../_shared/rules.md`, `../../_shared/voice.md`, `../../_shared/definition-of-done.md` (CAIQ Answer Fields)
- Reference (every run): `../../_templates/answer-block.md`

Do NOT load: `../../_shared/policies/` (facts come only from the evidence file), other batches, `../../eval/`.

## Process

1. Stop if the evidence file or its check is missing or not `pass`.
2. Copy `answer-block.md` once per question. DIRECT: draft within the allowed values and limits. PARTIAL: draft only what the evidence supports, Status PARTIAL. NONE: Answer `[NEEDS HUMAN INPUT]`, with the reason. Cite the evidence behind every answer.
3. Nothing outside the evidence: no new facts, dates, numbers, certifications or commitments.

## Outputs

- `[client-slug]-[domain-slug]-draft-answers.md` (one answer block per question ID) -> `output/`

## Check

A fresh session given only this contract, the evidence file and the drafts answers: does every sentence map to a cited quote, and does every answer use an allowed value and have a Status? It writes `output/[client-slug]-[domain-slug]-check.md`, first line `pass` or `fail: <why>`.
