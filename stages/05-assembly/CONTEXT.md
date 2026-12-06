# Stage 05: Assembly

One job: apply the reviewers' decisions and build the final response with an audit trail.

## Inputs

| Source | File/Location | Section/Scope | Why |
|--------|---------------|---------------|-----|
| Cleared answers | ../04-compliance-review/output/batches/[client-slug]-*-cleared.md | All batch files | Answers that passed review |
| Review flags | ../04-compliance-review/output/[client-slug]-review-flags.md | Full file, with Decisions | Human-decided answers |
| Question list | ../01-intake/output/[client-slug]-questions.md | Full file | Original order and format |
| Answer style | ../../_config/answer-style.md | Format Rules | Final formatting |

## Process

1. Stop and report if any Decision field in the review flags is blank.
2. Apply each decision: keep approved answers, use edited text, mark declined questions as declined.
3. Merge with cleared answers and order by the original question list.
4. Build an audit trail mapping each answer to its sources and, for flagged answers, its reviewer and decision.
5. If the source was a CAIQ spreadsheet, run from the workspace root: `python _tools/fill_caiq.py stages/01-intake/input/<file>.xlsx stages/05-assembly/output/[client-slug]-final-response.md`. It refuses to write while gaps or invalid values remain.

## Outputs

| Artifact | Location | Format |
|----------|----------|--------|
| Final response | output/[client-slug]-final-response.md | Answer block format, questions in original order |
| Completed questionnaire | output/[client-slug]-final-response.xlsx | Client's spreadsheet with answer columns filled (CAIQ only) |
| Audit trail | output/[client-slug]-audit-trail.md | Table: ID, Sources, Reviewer, Decision |

## Audit

| Check | Pass Condition |
|-------|----------------|
| Complete | Answer count equals the question list count |
| Decided | No blank Decisions and no `[NEEDS HUMAN INPUT]` left in the final response |
