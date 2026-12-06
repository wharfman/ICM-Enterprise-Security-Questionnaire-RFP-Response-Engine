# 04_compliance-review - flag edge cases for reviewers

One job: check drafts against evidence and gather every edge case into ONE file for the security and legal reviewers. Two modes: `check` (once per batch) and `merge` (once, after every batch).

## Inputs

- Working (this run, check): `../03_drafting/output/[client-slug]-[domain-slug]-draft-answers.md`
- Working (this run, check): `../02_evidence-lookup/output/[client-slug]-[domain-slug]-evidence.md` (entries the drafts cite)
- Working (this run, check): `../01_intake/output/batches/[client-slug]-[domain-slug].md` (question text for the flags)
- Working (this run, merge): `output/batches/[client-slug]-*-flags.md`, `output/batches/[client-slug]-*-cleared.md`
- Reference (every run): `../../_shared/rules.md`, `../../_shared/review-rules.md`
- Reference (every run): `../../_templates/review-flag.md`

Do NOT load: `../../_shared/policies/`, other batches in check mode, `../../eval/`.

## Process

1. Stop if a draft file or its check is missing or not `pass`. In merge mode, stop and list any batch from `01_intake` whose check file in `output/batches/` is missing or not `pass`.
2. Check mode: re-check each answer against its cited quotes, and flag it with `review-flag.md` if it:
   - is PARTIAL or `[NEEDS HUMAN INPUT]`;
   - cites a STALE approved answer;
   - makes an absolute claim (always, never, 100%) or a commitment;
   - touches a legal review topic;
   - does not match its evidence. That means a sentence the quotes don't support, or a Yes to a question with parts the quotes don't cover.

   Copy every unflagged block unchanged to the cleared file. Start each file with a one-line count, for example "5 of 8 answers flagged".
3. Merge mode: combine all batch flags into one file, grouped by reviewer, then domain, with counts at the top.
4. Leave every Decision blank. Only reviewers fill it.

## Outputs

- `[client-slug]-[domain-slug]-flags.md`, `[client-slug]-[domain-slug]-cleared.md`, `[client-slug]-[domain-slug]-check.md` (check mode) -> `output/batches/`
- `[client-slug]-review-flags.md` (merge mode) -> `output/`

## Check

- Check mode: confirm that every question in the batch is in exactly one of the flags or cleared files, that cleared blocks are unchanged from the drafts, and that every Decision is blank. Write `output/batches/[client-slug]-[domain-slug]-check.md`.
- Merge mode, and the stage as a whole: the security and legal reviewers fill every Decision in `[client-slug]-review-flags.md` (approve, edit with new text, or decline). Then one of them writes `output/[client-slug]-check.md`, first line `pass`.
