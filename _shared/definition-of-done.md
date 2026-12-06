# Definition of Done

Who it is for: a customer's security or procurement team reviewing GitLab.com. They need every question answered, every answer traceable to a source, and anything uncertain decided by a named person, not guessed.

## A Finished Deliverable

- The client's questionnaire returned in its own format (for CAIQ: the xlsx with answer columns filled), questions in the original order.
- An audit trail mapping each answer to its sources and, for reviewed answers, the reviewer and decision.
- No `[NEEDS HUMAN INPUT]` left: every gap is answered by a reviewer or explicitly declined.

## CAIQ Answer Fields

- Answer: one of the values in the batch header (CAIQ v4.1: Yes, No, NA), or `[NEEDS HUMAN INPUT]`. On a PARTIAL match, answer Yes only if the evidence supports the main thing the question asks; otherwise `[NEEDS HUMAN INPUT]`.
- Ownership: one of the values in the batch header (CAIQ v4.1: CSP-owned, CSC-owned, 3rd-party outsourced, Shared CSP and CSC, Shared CSP and 3rd-party, Not Determined). Choose from the evidence, never by assumption: CSP-owned when it describes GitLab running the control; a Shared value when it names a customer or third-party duty; Not Determined when it is silent.
- Description: how GitLab.com meets the control. Required for every Yes. Plain text, no Markdown links.
- CSC Responsibilities: what the customer must do, only when ownership is shared or CSC-owned; otherwise leave the line out.
- Citations: the evidence IDs behind the answer (on a PARTIAL `[NEEDS HUMAN INPUT]` block, the partial evidence for the reviewer), or `none` when the evidence Match is NONE.

Stages 03 to 05 write answers in the block format in `_templates/answer-block.md`. `_tools/caiq_common.py` parses it, so the field names are fixed.
