# Stage 01: Intake

One job: turn the client's raw questionnaire into a clean, numbered question list. Do not answer anything.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|---------------|---------------|-----|
| Client questionnaire | input/[client-slug]-* | Full file | Raw questions to parse |

## Process

1. Record the source format and any answer rules the client states (Yes/No only, character limits, required attachments).
2. Give every question a stable ID. Keep the client's numbering if it has one.
3. Copy each question verbatim with its section, answer type and limit.
4. Split compound questions into parts (Q12a, Q12b) and note the parent ID.
5. List anything unparseable or ambiguous under an Issues heading.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Question list | output/[client-slug]-questions.md | Table: ID, Section, Question (verbatim), Answer type, Limit; then Issues |

## Audit

| Check | Pass Condition |
|-------|----------------|
| Coverage | Every question in the source appears exactly once |
| Verbatim | Question text matches the source word for word |
