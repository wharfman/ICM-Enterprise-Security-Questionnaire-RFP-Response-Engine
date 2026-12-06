<!-- Flags file layout: "# [client-slug]: [CODE] review flags", then one line "N of M answers flagged (security X, legal Y).", then one block per flagged question (below). Cleared file layout: "# [client-slug]: [CODE] cleared answers", then "N of M answers cleared.", then the unflagged answer blocks copied unchanged. A finished example: review-flags-example.md. -->
### {QUESTION-ID}
- Domain: {domain code}
- Reviewer: {security | legal}
- Reasons: {one or more of: PARTIAL, NEEDS HUMAN INPUT, STALE, absolute claim, commitment, legal topic, evidence mismatch}
- Note: {one or two sentences: what exactly the reviewer should look at}
- Question: {verbatim, from the batch file}
- Draft: {Answer: ... Ownership: ... Description: ...}
- Evidence:
  - {E1 (file path, Section): "quote, with links written as text (url)"; one bullet per cited E ID, or "none found"}
- Decision: {left blank; reviewer writes approve, edit, or decline}
- Edited answer: {reviewer's text when Decision is edit}
