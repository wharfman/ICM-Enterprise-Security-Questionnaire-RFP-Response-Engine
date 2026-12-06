# Stage 02: Retrieval

One job: find the evidence for each question in the permanent knowledge base. Do not draft answers.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|---------------|---------------|-----|
| Question list | ../01-intake/output/[client-slug]-questions.md | Full file | Questions to research |
| Policies | ../../shared/policies/ | Only files matching each question's topic | Source of truth |
| Approved answers | ../../shared/approved-answers/ | Matching entries only | Reusable wording |
| Framework mapping | ../../shared/frameworks/ | Only the framework this questionnaire uses | Control references |
| Review rules | ../../_config/review-rules.md | Approved Answer Max Age | Flag stale answers |

## Process

1. For each question, search the inputs above for relevant passages.
2. Record each passage as an exact quote with file path and section heading.
3. If an approved answer matches, record it with its approval date. Mark it STALE if older than the max age.
4. Rate the match: DIRECT, PARTIAL or NONE.
5. If nothing is found, write NO SOURCE. Never infer or guess a fact.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Evidence map | output/[client-slug]-evidence.md | One section per question ID: quotes, citations, match rating |

## Audit

| Check | Pass Condition |
|-------|----------------|
| Coverage | Every question ID has an entry |
| Quotes | Every quote appears word for word in its cited file |
| No inference | No entry contains a fact that is not quoted from a source |
