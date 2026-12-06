# 02_evidence-lookup - find evidence for one batch

One job: find the evidence for each question in one domain batch. Draft nothing.

## Inputs

- Working (this run): `../01_intake/output/batches/[client-slug]-[domain-slug].md` (the questions and the CCM controls they test)
- Working (this run): `../01_intake/output/[client-slug]-check.md` (must say `pass`)
- Reference (every run): `../../_shared/rules.md`, `../../_templates/evidence-entry.md`
- Reference (every run): `../../_shared/frameworks/ccm-v4.1-domain-map.md` (this domain's row and the Cross-Domain list only)
- Reference (every run): the policy pages that row points to, under `../../_shared/policies/gitlab-handbook/`
- Reference (every run): `../../_shared/approved-answers/` (matching entries only), `../../_shared/company-profile.md` (Products in Scope), `../../_shared/review-rules.md` (Approved Answer Max Age)

Do NOT load: `INDEX.md` whole (search it instead), other batches, `../../_shared/frameworks/ccm-v4.1/`, `../../eval/`.

## Process

1. Stop if the batch file is missing or `01_intake`'s check is not `pass`.
2. For each question, start with the pages in this domain's row of the domain map and the Cross-Domain list. If they don't answer it, text-search `_shared/policies/` for the question's key terms. Open only the sections that match.
3. Write one entry per question by copying `evidence-entry.md`: each quote word for word with File, Section and URL. Note any approved answer, marked STALE if it is past the max age. Set Match to DIRECT, PARTIAL (say what's missing on the Limits line) or NONE.
4. Never infer. If nothing answers the question, set Match to NONE and write a Gap line: `[NEEDS HUMAN INPUT]` and what evidence would answer it.
5. If a useful page was missing from the domain map's row, list it under a "Map additions" heading at the end of the evidence file. A person decides whether to add it to the map.

## Outputs

- `[client-slug]-[domain-slug]-evidence.md` (one entry per question ID) -> `output/`

## Check

Run `python _tools/verify_quotes.py stages/02_evidence-lookup/output/[client-slug]-[domain-slug]-evidence.md stages/01_intake/output/batches/[client-slug]-[domain-slug].md`. It confirms every question has an entry, every quote appears word for word in its file, and every Section and URL matches that file. It writes `output/[client-slug]-[domain-slug]-check.md`. On `fail`, fix the entries it names and run it again.
