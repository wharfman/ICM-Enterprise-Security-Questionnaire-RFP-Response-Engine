# Stage 04: Compliance Review

One job: check drafts against evidence and collect every edge case in ONE file for the security and legal reviewers. Runs in two modes: `check` (one batch per session) and `merge` (once, after all batches are checked).

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|---------------|---------------|-----|
| Draft answers (check) | ../03-drafting/output/[client-slug]-[domain-code]-draft-answers.md | Full file | Answers to check |
| Evidence map (check) | ../02-evidence-lookup/output/[client-slug]-[domain-code]-evidence.md | Entries cited by each answer | Verify claims |
| Review rules | ../../_config/review-rules.md | Full file | Reviewers and legal topics |
| Batch flags (merge) | output/batches/[client-slug]-[domain-code]-flags.md | All batch files | Merge into one review file |

## Process

Check mode, per batch:
1. Re-check every answer against the evidence it cites.
2. Flag an answer if it is PARTIAL or `[NEEDS HUMAN INPUT]`, cites STALE evidence, makes an absolute claim (always, never, 100%), makes a contractual commitment, touches a legal review topic, or fails step 1.
3. For each flag, record: question, draft answer, evidence, reason, reviewer (security or legal), and an empty Decision field.
4. Copy every unflagged answer to the batch's cleared file unchanged.

Merge mode, once:
5. Confirm every batch from stage 01 has a flags file and a cleared file. Stop and report any missing batch.
6. Combine all batch flags into one review file, grouped by reviewer, then by domain.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Batch flags | output/batches/[client-slug]-[domain-code]-flags.md | One section per flag, Decision left blank |
| Batch cleared answers | output/batches/[client-slug]-[domain-code]-cleared.md | Answer block format, copied unchanged |
| Review flags (merged) | output/[client-slug]-review-flags.md | The single file reviewers work in |

## Checkpoints

| After Step | Agent Presents | Human Decides |
|------------|----------------|---------------|
| 6 | Flag count by reason, reviewer and domain | Fill each Decision: approve, edit (with new text) or decline |

## Audit

| Check | Pass Condition |
|-------|----------------|
| Partition | Every question ID in a batch is in exactly one of its flags or cleared files |
| Merge | Merged flag count equals the sum of batch flag counts |
