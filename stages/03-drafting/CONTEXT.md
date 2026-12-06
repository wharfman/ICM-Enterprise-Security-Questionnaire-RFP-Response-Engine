# Stage 03: Drafting

One job: write answers using only the evidence map.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|---------------|---------------|-----|
| Evidence map | ../02-retrieval/output/[client-slug]-evidence.md | Full file | The only allowed facts |
| Question list | ../01-intake/output/[client-slug]-questions.md | Answer type and Limit columns | Format constraints |
| Answer style | ../../_config/answer-style.md | Full file | Tone and format rules |

## Process

1. DIRECT match: draft the answer within the answer type and limit.
2. PARTIAL match: draft only what the evidence supports and mark the answer PARTIAL.
3. NONE or NO SOURCE: leave the answer blank and mark it NEEDS INPUT.
4. After each answer, cite the evidence it uses (file and section).
5. Never add facts, certifications, dates, numbers or commitments that are not in the evidence.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Draft answers | output/[client-slug]-draft-answers.md | One section per question ID: answer, status, citations |

## Audit

| Check | Pass Condition |
|-------|----------------|
| Traceable | Every sentence maps to a cited quote in the evidence map |
| Limits | Every answer fits its answer type and character limit |
| Status | Every answer is marked DRAFTED, PARTIAL or NEEDS INPUT |
