# Answer Style

## Tone
{{ANSWER_TONE}}

## Format Rules
- Respect the answer type and character limit recorded for each question.
- Yes/No questions: start with Yes or No, then one supporting sentence.
- Never promise future work, timelines or contractual terms unless the evidence states them.

## CAIQ Answers
- Answer: one of the values listed in the batch header (CAIQ v4.1: Yes, No, NA).
- Ownership: one of the values listed in the batch header (CAIQ v4.1: CSP-owned, CSC-owned, 3rd-party outsourced, Shared CSP and CSC, Shared CSP and 3rd-party, Not Determined).
- Description: how GitLab.com meets the control. Required for every Yes. Plain text, no Markdown links.
- CSC Responsibilities: what the customer must do, only when ownership is shared or CSC-owned.

## Answer Block Format
Stages 03, 04 and 05 write one block per question, exactly like this. Scripts parse it (`_tools/caiq_common.py`), so keep the field names. Unknown or missing fields are allowed; a gap is written as `[NEEDS HUMAN INPUT]` in the Answer field.

```
### A&A-01.1
- Answer: Yes
- Ownership: CSP-owned
- Description: One or more lines of text.
- CSC Responsibilities:
- Status: DRAFTED
- Citations: security/isms.md#Scope (https://handbook.gitlab.com/handbook/security/isms/)
```
