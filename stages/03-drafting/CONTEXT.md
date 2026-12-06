# Stage 03: Drafting

One job: write answers for one domain batch using only its evidence map.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|---------------|---------------|-----|
| Evidence map | ../02-evidence-lookup/output/[client-slug]-[domain-code]-evidence.md | Full file | The only allowed facts |
| Domain batch | ../01-intake/output/batches/[client-slug]-[domain-code].md | Answer type and Limit columns | Format constraints |
| Answer style | ../../_config/answer-style.md | Full file | Tone, CAIQ fields and answer block format |

## Process

1. DIRECT match: draft the answer within the answer type and limit.
2. PARTIAL match: draft only what the evidence supports and mark the answer PARTIAL.
3. NONE or `[NEEDS HUMAN INPUT]`: write `[NEEDS HUMAN INPUT]` as the Answer and carry the reason forward.
4. After each answer, cite the evidence it uses (file, section and source URL).
5. Never add facts, certifications, dates, numbers or commitments that are not in the evidence.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Draft answers | output/[client-slug]-[domain-code]-draft-answers.md | Answer block format (answer-style.md), one block per question ID |

## Audit

| Check | Pass Condition |
|-------|----------------|
| Traceable | Every sentence maps to a cited quote in the evidence map |
| Limits | Every answer fits its answer type and character limit |
| Status | Every answer is marked DRAFTED, PARTIAL or `[NEEDS HUMAN INPUT]` |
