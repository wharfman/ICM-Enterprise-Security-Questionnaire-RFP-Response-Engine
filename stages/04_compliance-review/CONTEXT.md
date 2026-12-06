# 04_compliance-review - flag edge cases for reviewers

One job: check drafts against evidence and gather every edge case into ONE file for the security and legal reviewers. Two modes: `check` (once per batch) and `merge` (once, after every batch).

## Inputs

- Working (this run, check): `../03_drafting/output/[client-slug]-[domain-slug]-draft-answers.md`
- Working (this run, check): `../02_evidence-lookup/output/[client-slug]-[domain-slug]-evidence.md` (entries the drafts cite)
- Working (this run, check): `../01_intake/output/batches/[client-slug]-[domain-slug].md` (question text for the flags)
- Working (this run, merge): `output/batches/[client-slug]-*-flags.md`, `output/batches/[client-slug]-*-cleared.md`
- Reference (every run): `../../_shared/rules.md`, `../../_shared/review-rules.md`
- Reference (every run): `../../_templates/review-flag.md` (file layouts and the flag block), `../../_templates/review-flags-example.md` (a finished flag)

Do NOT load: `../../_shared/policies/`, other batches in check mode, `../../eval/`.

## Process

1. Stop if a draft file or its check is missing or not `pass`. In merge mode, stop and list any batch from `01_intake` whose check file in `output/batches/` is missing or not `pass`.
2. Check mode: re-check each answer against its cited quotes, and flag it with `review-flag.md` if it:
   - is PARTIAL or `[NEEDS HUMAN INPUT]`;
   - cites a STALE approved answer;
   - makes an absolute claim (always, never, every, 100%) or a commitment in its own words. Policy wording quoted in the evidence ("must", "every") does not count;
   - touches a legal review topic;
   - does not match its evidence. That means a sentence the quotes don't support, or a Yes to a question with parts the quotes don't cover.

   Copy every unflagged block unchanged to the cleared file. Lay out both files as `review-flag.md` describes.
3. Merge mode: combine all batch flags into one file, grouped by reviewer, then domain. Keep every Decision reviewers already filled in a batch file. Put counts at the top: flags, decided, still blank.
4. Never fill a Decision. Only reviewers do, either in a batch flags file once that batch's check passes (early review) or in the merged file.

## Outputs

- `[client-slug]-[domain-slug]-flags.md`, `[client-slug]-[domain-slug]-cleared.md`, `[client-slug]-[domain-slug]-check.md` (check mode) -> `output/batches/`
- `[client-slug]-review-flags.md` (merge mode) -> `output/`

## Check

- Check mode: confirm that every question in the batch is in exactly one of the flags or cleared files, that cleared blocks are unchanged from the drafts, and that no Decision was filled by this stage. Write `output/batches/[client-slug]-[domain-slug]-check.md`.
- Merge mode, and the stage as a whole: the security and legal reviewers fill every Decision still blank in `[client-slug]-review-flags.md` (approve, edit with new text, or decline). Then one of them writes `output/[client-slug]-check.md`, first line `pass`.
