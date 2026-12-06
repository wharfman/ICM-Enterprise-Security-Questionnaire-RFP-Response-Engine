# 02_evidence-lookup - find evidence for one batch

One job: find the evidence for each question in one domain batch. Draft nothing.

## Inputs

- Working (this run): `../01_intake/output/batches/[client-slug]-[domain-slug].md` (the questions and the CCM controls they test)
- Working (this run): `output/[client-slug]-[domain-slug]-candidates.md` (made in step 2; read one question's section at a time)
- Reference (every run): `../../_shared/rules.md`, `../../_templates/evidence-entry.md`
- Reference (every run): the policy sections the candidates point to, under `../../_shared/policies/` (open the named Section, not the whole file)
- Reference (every run): `../../_shared/approved-answers/` (matching entries only), `../../_shared/company-profile.md` (Products in Scope), `../../_shared/review-rules.md` (Approved Answer Max Age)

Do NOT load: `../../_shared/policies/gitlab-handbook/INDEX.md` (use the search tool), other batches, `../../_shared/frameworks/ccm-v4.1/`, `../../eval/`.

## Process

1. Stop if the batch file is missing or `01_intake`'s check is not `pass`.
2. Run `python _tools/search_handbook.py --batch stages/01_intake/output/batches/[client-slug]-[domain-slug].md`. For each question, open its candidate sections; if none fit, search again with your own words: `python _tools/search_handbook.py "<query>" --domain <CODE>`. Write one entry per question by copying `evidence-entry.md`: each quote word for word with File, Section and URL; any approved answer, marked STALE if past the max age; Match DIRECT, PARTIAL or NONE.
3. Never infer. If nothing answers the question, Match NONE and a Gap line: `[NEEDS HUMAN INPUT]` and what evidence would answer it.

## Outputs

- `[client-slug]-[domain-slug]-evidence.md` (one entry per question ID) -> `output/`

## Check

Run `python _tools/verify_quotes.py evidence stages/02_evidence-lookup/output/[client-slug]-[domain-slug]-evidence.md stages/01_intake/output/batches/[client-slug]-[domain-slug].md`. It confirms every question has an entry and every quote, section and URL matches its file, and writes `output/[client-slug]-[domain-slug]-check.md`. On `fail`, fix the entries it names and run it again.
