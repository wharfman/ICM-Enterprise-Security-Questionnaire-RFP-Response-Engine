# 04_compliance-review - flag edge cases for reviewers

One job: check drafts against evidence and gather every edge case into ONE file for the security and legal reviewers. Two modes: `check` (once per batch) and `merge` (once, after every batch).

## Inputs

- Working (this run, check): `../03_drafting/output/[client-slug]-[domain-slug]-draft-answers.md`
- Working (this run, check): `../02_evidence-lookup/output/[client-slug]-[domain-slug]-evidence.md` (entries the drafts cite)
- Working (this run, merge): `output/batches/[client-slug]-*-flags.md`, `output/batches/[client-slug]-*-cleared.md`
- Reference (every run): `../../_shared/rules.md`, `../../_shared/review-rules.md`
- Reference (every run): `../../_templates/review-flag.md`

Do NOT load: `../../_shared/policies/`, other batches in check mode, `../../eval/`.

## Process

1. Stop if a draft file or its check is missing or not `pass`. In merge mode, stop and list any batch from `01_intake` without a flags and a cleared file.
2. Check mode: re-check each answer against its cited evidence. Flag it, using `review-flag.md`, if it is PARTIAL or `[NEEDS HUMAN INPUT]`, cites STALE evidence, makes an absolute claim (always, never, 100%), makes a commitment, touches a legal review topic, or does not match its evidence. Copy every unflagged block unchanged to the cleared file. Merge mode: combine all batch flags into one file, grouped by reviewer, then domain, with counts at the top.
3. Leave every Decision blank. Only reviewers fill it.

## Outputs

- `[client-slug]-[domain-slug]-flags.md`, `[client-slug]-[domain-slug]-cleared.md` (check mode) -> `output/batches/`
- `[client-slug]-review-flags.md` (merge mode) -> `output/`

## Check

The security and legal reviewers fill every Decision in `[client-slug]-review-flags.md` (approve, edit with new text, or decline). Then one of them writes `output/[client-slug]-check.md`, first line `pass`.
