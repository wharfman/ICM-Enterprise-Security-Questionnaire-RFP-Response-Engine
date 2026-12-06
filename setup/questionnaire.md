# Setup Questionnaire

Ask all questions at once, as one numbered list. Offer the default where one is given. Ask once; these are system-level answers, not per-deal answers.

1. Company legal name. -> `{{COMPANY_NAME}}`
2. Products or services in scope for security reviews. -> `{{PRODUCTS_IN_SCOPE}}`
3. Certifications and attestations held, with report dates (for example SOC 2 Type II, ISO 27001). -> `{{CERTIFICATIONS}}`
4. Hosting providers and data regions. -> `{{HOSTING_AND_REGIONS}}`
5. Security owner who decides technical flags. -> `{{SECURITY_REVIEWER}}`
6. Legal owner who decides contractual flags. -> `{{LEGAL_REVIEWER}}`
7. Answer tone. Default: concise, factual, third person using the company name. -> `{{ANSWER_TONE}}`
8. Topics that always need legal review. Default: liability, indemnity, insurance, breach notification timelines, data residency commitments, audit rights. -> `{{LEGAL_REVIEW_TOPICS}}`
9. Maximum age of an approved answer before it must be re-reviewed. Default: 12 months. -> `{{APPROVED_ANSWER_MAX_AGE}}`

## After Answers

1. Replace each placeholder in `_config/` with its answer.
2. Search `_config/` for `{{` and confirm none remain.
3. Remind the user to add policy documents to `shared/policies/`, prior approved answers to `shared/approved-answers/`, and framework mappings to `shared/frameworks/`.
