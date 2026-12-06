# Definition of Done

Who it is for: a customer's security or procurement team reviewing GitLab.com. They need every question answered, every answer traceable to a source, and anything uncertain decided by a named person, not guessed.

## A Finished Deliverable

- The client's questionnaire returned in its own format (for CAIQ: the xlsx with answer columns filled), questions in the original order.
- An audit trail mapping each answer to its sources and, for reviewed answers, the reviewer and decision.
- No `[NEEDS HUMAN INPUT]` left: every gap is answered by a reviewer or explicitly declined.

## CAIQ Answer Fields

- Answer: one of the values in the batch header (CAIQ v4.1: Yes, No, NA).
- Ownership: one of the values in the batch header (CAIQ v4.1: CSP-owned, CSC-owned, 3rd-party outsourced, Shared CSP and CSC, Shared CSP and 3rd-party, Not Determined).
- Description: how GitLab.com meets the control. Required for every Yes. Plain text, no Markdown links.
- CSC Responsibilities: what the customer must do, only when ownership is shared or CSC-owned.

Stages 03 to 05 write answers in the block format in `_templates/answer-block.md`. `_tools/caiq_common.py` parses it, so the field names are fixed.
