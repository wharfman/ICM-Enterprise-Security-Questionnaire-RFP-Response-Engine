# Stage 04: Compliance Review

One job: check the draft against the evidence and collect every edge case in one file for the security and legal reviewers.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|---------------|---------------|-----|
| Draft answers | ../03-drafting/output/[client-slug]-draft-answers.md | Full file | Answers to check |
| Evidence map | ../02-retrieval/output/[client-slug]-evidence.md | Entries cited by each answer | Verify claims |
| Review rules | ../../_config/review-rules.md | Full file | Reviewers and legal topics |

## Process

1. Re-check every answer against the evidence it cites.
2. Flag an answer if it is PARTIAL or NEEDS INPUT, cites STALE evidence, makes an absolute claim (always, never, 100%), makes a contractual commitment, touches a legal review topic, or fails step 1.
3. For each flag, record: question, draft answer, evidence, reason, reviewer (security or legal), and an empty Decision field.
4. Copy every unflagged answer to the cleared answers file unchanged.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Review flags | output/[client-slug]-review-flags.md | One section per flag, grouped by reviewer, Decision left blank |
| Cleared answers | output/[client-slug]-cleared-answers.md | Same format as draft answers |

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|----------------|---------------|
| 4 | Flag count by reason and reviewer | Fill each Decision: approve, edit (with new text) or decline |

## Audit

| Check | Pass Condition |
|-------|----------------|
| Partition | Every question ID is in exactly one of the two output files |
