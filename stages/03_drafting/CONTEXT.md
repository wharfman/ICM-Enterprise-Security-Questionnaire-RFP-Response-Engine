# 03_drafting - draft answers from evidence

One job: write answers for one domain batch using only its evidence file.

## Inputs

- Working (this run): `../02_evidence-lookup/output/[client-slug]-[domain-slug]-evidence.md` (the only allowed facts)
- Working (this run): `../01_intake/output/batches/[client-slug]-[domain-slug].md` (answer values and limits in its header)
- Reference (every run): `../../_shared/rules.md`, `../../_shared/voice.md`, `../../_shared/definition-of-done.md` (CAIQ Answer Fields)
- Reference (every run): `../../_templates/answer-block.md`

Do NOT load: `../../_shared/policies/` (facts come only from the evidence file), other batches, `../../eval/`.

## Process

1. Stop if the evidence file is missing or `02_evidence-lookup`'s check for this batch is not `pass`.
2. Copy `answer-block.md` once per question.
   - DIRECT: draft an answer within the allowed values and limits.
   - PARTIAL: draft only what the evidence supports, and set Status to PARTIAL. Answer Yes only if the evidence supports the main thing the question asks; otherwise `[NEEDS HUMAN INPUT]`.
   - NONE: set Answer to `[NEEDS HUMAN INPUT]` and give the reason.
   - Cite the evidence behind every answer by its IDs from the evidence entry (E1, E2). Choose Ownership from the evidence, per `definition-of-done.md`.
3. Use nothing outside the evidence: no new facts, dates, numbers, certifications or commitments.

## Outputs

- `[client-slug]-[domain-slug]-draft-answers.md` (one answer block per question ID) -> `output/`

## Check

Re-read the draft file against the batch and the evidence file. Pass only if all of these hold:
- every question in the batch has a block;
- every Answer is a value from the batch header or `[NEEDS HUMAN INPUT]`, and every Ownership is a value from the batch header;
- every answer except `[NEEDS HUMAN INPUT]` cites E IDs that exist in its question's evidence entry;
- no answer rests on a NONE entry.

Write `output/[client-slug]-[domain-slug]-check.md`, first line `pass` or `fail: <the first problem>`. Whether each sentence is truly supported by its quotes is judged in `04_compliance-review`.
