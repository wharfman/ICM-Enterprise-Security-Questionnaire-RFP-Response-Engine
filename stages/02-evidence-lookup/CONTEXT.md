# Stage 02: Evidence Lookup

One job: find the evidence for each question in one domain batch. Do not draft answers.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|---------------|---------------|-----|
| Domain batch | ../01-intake/output/batches/[client-slug]-[domain-code].md | Full file | Questions, and the CCM controls they test |
| Handbook index | ../../shared/policies/gitlab-handbook/INDEX.md | Search it; do not load it whole | Find candidate files |
| Policies | ../../shared/policies/ | Only files matching each question's topic | Source of truth |
| Approved answers | ../../shared/approved-answers/ | Matching entries only | Reusable wording |
| Domain map | ../../shared/frameworks/ccm-v4.1-domain-map.md | This domain's row and Cross-Domain list | Where to search first |
| Company profile | ../../_config/company-profile.md | Products in Scope | Ignore evidence for other products |
| Review rules | ../../_config/review-rules.md | Approved Answer Max Age | Flag stale answers |

## Process

1. For each question, search the inputs above for relevant passages.
2. Record each passage as an exact quote with file path, section heading and the source URL from the file's first line.
3. If an approved answer matches, record it with its approval date. Mark it STALE if older than the max age.
4. Rate the match: DIRECT, PARTIAL or NONE.
5. If nothing is found, write `[NEEDS HUMAN INPUT]` and what kind of evidence would answer it. Never infer or guess a fact.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Evidence map | output/[client-slug]-[domain-code]-evidence.md | One section per question ID: quotes, citations, match rating |

## Audit

| Check | Pass Condition |
|-------|----------------|
| Coverage | Every question ID in the batch has an entry |
| Quotes | Every quote appears word for word in its cited file |
| No inference | No entry contains a fact that is not quoted from a source |
