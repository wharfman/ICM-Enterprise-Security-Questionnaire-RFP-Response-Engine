# Setup Questionnaire

Ask all questions at once, as one numbered list. Offer the default where one is given. Ask once; these are system-level answers, not per-deal answers.

Already set for the GitLab test bed: company name (GitLab Inc.) and product scope (GitLab.com), in `_config/company-profile.md`.

1. Certifications and attestations held, with report dates. Default: take them from the handbook snapshot and cite the page. -> `{{CERTIFICATIONS}}`
2. Hosting providers and data regions. Default: take them from the handbook snapshot and cite the page. -> `{{HOSTING_AND_REGIONS}}`
3. Security owner who decides technical flags. -> `{{SECURITY_REVIEWER}}`
4. Legal owner who decides contractual flags. -> `{{LEGAL_REVIEWER}}`
5. Answer tone. Default: concise, factual, third person using the company name. -> `{{ANSWER_TONE}}`
6. Topics that always need legal review. Default: liability, indemnity, insurance, breach notification timelines, data residency commitments, audit rights. -> `{{LEGAL_REVIEW_TOPICS}}`
7. Maximum age of an approved answer before it must be re-reviewed. Default: 12 months. -> `{{APPROVED_ANSWER_MAX_AGE}}`

## After Answers

1. Replace each placeholder in `_config/` with its answer.
2. Search `_config/` for `{{` and confirm none remain.
3. Confirm `shared/policies/gitlab-handbook/INDEX.md` exists; if not, run `python setup/scripts/ingest_handbook.py`.
