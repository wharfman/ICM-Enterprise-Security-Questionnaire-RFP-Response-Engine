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
2. Copy `answer-block.md` once per question. DIRECT: draft within the allowed values and limits. PARTIAL: draft only what the evidence supports, Status PARTIAL. NONE: Answer `[NEEDS HUMAN INPUT]`, with the reason. Cite the evidence behind every answer by its IDs from the evidence entry (E1, E2).
3. Nothing outside the evidence: no new facts, dates, numbers, certifications or commitments.

## Outputs

- `[client-slug]-[domain-slug]-draft-answers.md` (one answer block per question ID) -> `output/`

## Check

Run `python _tools/verify_quotes.py drafts stages/03_drafting/output/[client-slug]-[domain-slug]-draft-answers.md stages/02_evidence-lookup/output/[client-slug]-[domain-slug]-evidence.md stages/01_intake/output/batches/[client-slug]-[domain-slug].md`. It confirms every question has a block with an allowed value and a Status, and every answer cites evidence IDs that exist for its question and is not built on a NONE match. It writes `output/[client-slug]-[domain-slug]-check.md`. Whether each sentence is truly supported by its quotes is judged in `04_compliance-review`.
