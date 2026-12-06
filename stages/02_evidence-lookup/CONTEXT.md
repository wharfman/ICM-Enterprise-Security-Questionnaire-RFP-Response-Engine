# 02_evidence-lookup - find evidence for one batch

One job: find the evidence for each question in one domain batch. Draft nothing.

## Inputs

- Working (this run): `../01_intake/output/batches/[client-slug]-[domain-slug].md` (the questions and the CCM controls they test)
- Reference (every run): `../../_shared/rules.md`
- Reference (every run): `../../_shared/frameworks/ccm-v4.1-domain-map.md` (this domain's row and the Cross-Domain list only)
- Reference (every run): `../../_shared/policies/gitlab-handbook/INDEX.md` (search it; do not load it whole)
- Reference (every run): `../../_shared/policies/` and `../../_shared/approved-answers/` (only files matching each question)
- Reference (every run): `../../_shared/company-profile.md` (Products in Scope), `../../_shared/review-rules.md` (Approved Answer Max Age)

Do NOT load: other batches, `../../_shared/frameworks/ccm-v4.1/` (spreadsheets and PDFs), `../../eval/`.

## Process

1. Stop if the batch file or `01_intake`'s check is missing or not `pass`.
2. For each question, find relevant passages and record each as an exact quote with file path, section heading and source URL. Record any matching approved answer with its approval date, marked STALE if older than the max age. Rate the match DIRECT, PARTIAL or NONE.
3. Never infer. If nothing is found, write `[NEEDS HUMAN INPUT]` and what kind of evidence would answer it.

## Outputs

- `[client-slug]-[domain-slug]-evidence.md` (one section per question ID) -> `output/`

## Check

A fresh session given only this contract, the batch and the evidence file answers: does every question ID have an entry, and does every quote appear word for word in its cited file? It writes `output/[client-slug]-[domain-slug]-check.md`, first line `pass` or `fail: <why>`. Edit the output in place; the next stage reads whatever is here.
