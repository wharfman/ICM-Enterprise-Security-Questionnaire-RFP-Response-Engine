# 05_assembly - apply decisions, build the response

One job: apply the reviewers' decisions and build the final response with an audit trail.

## Inputs

- Working (this run): `../04_compliance-review/output/[client-slug]-review-flags.md` (with Decisions)
- Working (this run): `../04_compliance-review/output/batches/[client-slug]-*-cleared.md`
- Working (this run): `../01_intake/output/[client-slug]-questions.md` (original order)
- Working (this run): `../01_intake/input/[client-slug]-*` (the customer's original file)
- Reference (every run): `../../_shared/definition-of-done.md`, `../../_templates/answer-block.md`

Do NOT load: evidence or draft files, `../../_shared/policies/`, `../../eval/`.

## Process

1. Stop if `04_compliance-review`'s check is not `pass` or any Decision is blank.
2. Apply each decision (approved as is, edited text, or declined), merge with the cleared answers in the original question order, and build the audit trail (ID, sources, reviewer, decision). For a CAIQ spreadsheet, run `python _tools/fill_caiq.py stages/01_intake/input/<file>.xlsx stages/05_assembly/output/[client-slug]-final-response.md`.
3. No answer changes beyond what the reviewers decided.

## Outputs

- `[client-slug]-final-response.md` (answer blocks, original order) -> `output/`
- `[client-slug]-final-response.xlsx` (CAIQ only) -> `output/`
- `[client-slug]-audit-trail.md` -> `output/`

## Check

`_tools/fill_caiq.py` confirms every question has a valid answer and none says `[NEEDS HUMAN INPUT]`, and writes `output/[client-slug]-check.md`, first line `pass` or `fail: <why>`. For a non-CAIQ questionnaire, a person confirms the answer count equals the question list and writes the same file.
