# Stage 01: Intake

One job: turn the client's raw questionnaire into a numbered question list split into domain batches. Do not answer anything.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|---------------|---------------|-----|
| Client questionnaire | input/[client-slug]-* | Full file (via script for xlsx) | Raw questions to parse |
| Parser | scripts/parse_caiq.py | Usage docstring only | Deterministic CAIQ parsing |

## Process

1. If the questionnaire is a CAIQ spreadsheet, run `python stages/01-intake/scripts/parse_caiq.py <file> <client-slug>`. Do not parse a spreadsheet by reading it yourself.
2. For any other format, parse by hand: give every question a stable ID (keep the client's numbering), copy it verbatim with section, answer type and limit, and group by domain.
3. Split compound questions into parts (Q12a, Q12b) and note the parent ID.
4. List anything unparseable or ambiguous under an Issues heading in the question list.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Question list | output/[client-slug]-questions.md | Table: ID, Domain, Question (verbatim), Answer type, Limit; then Issues |
| Domain batches | output/batches/[client-slug]-[domain-code].md | Same table, one domain per file |

## Audit

| Check | Pass Condition |
|-------|----------------|
| Coverage | Question count in the list equals the source row count, and the batches add up to the same count |
| Verbatim | Question text matches the source word for word |
