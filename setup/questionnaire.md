# Setup questionnaire - configure the factory once

Ask all questions at once. Answers are written into `_shared/` as reference files; no run re-asks them. Offer the default where one is given.

Already set for the GitLab test bed: company name (GitLab Inc.) and product scope (GitLab.com) in `_shared/company-profile.md`, and the finished deliverable in `_shared/definition-of-done.md`.

1. Which certifications and attestations does the company hold, with report dates? Default: take them from the handbook snapshot and cite the page. Becomes `{{CERTIFICATIONS}}` in `_shared/company-profile.md`.
2. Which hosting providers and data regions serve the product? Default: from the handbook snapshot, cited. Becomes `{{HOSTING_AND_REGIONS}}` in `_shared/company-profile.md`.
3. What tone should answers take? Default: concise, factual, third person using the company name. Becomes `{{ANSWER_TONE}}` in `_shared/voice.md`.
4. Who decides security flags, and who decides legal flags? Becomes `{{SECURITY_REVIEWER}}` and `{{LEGAL_REVIEWER}}` in `_shared/review-rules.md`; these people perform stage 04's check.
5. Which topics always go to legal? Default: liability, indemnity, insurance, breach notification timelines, data residency commitments, audit rights. Becomes `{{LEGAL_REVIEW_TOPICS}}` in `_shared/review-rules.md`.
6. How old can an approved answer be before it must be re-reviewed? Default: 12 months. Becomes `{{APPROVED_ANSWER_MAX_AGE}}` in `_shared/review-rules.md`.
7. Which existing material should runs reuse (previously approved answers, policy documents)? Saved into `_shared/approved-answers/` and `_shared/policies/`, one home per fact.

## After the answers

1. Search `_shared/*.md` for `{{` and confirm none remain.
2. `pip install -r requirements.txt`
3. `python _tools/ingest_handbook.py` if `_shared/policies/gitlab-handbook/INDEX.md` is missing.
