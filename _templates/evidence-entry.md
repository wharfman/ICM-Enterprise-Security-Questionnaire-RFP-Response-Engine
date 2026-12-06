<!-- File layout: a "# [client-slug]: [CODE] evidence" title line, then one entry per question (below), then an optional "## Map additions" section last. Inside an entry every non-blank line is a heading, a "- Field:" line or a ">" quote line; put notes on the Limits or Gap line. -->
### {QUESTION-ID}
- Match: {DIRECT | PARTIAL | NONE}
- Limits: {only when Match is PARTIAL: what the question asks that the evidence does not show}
- Approved answer: {none | path under _shared/approved-answers/ (approved YYYY-MM-DD), add STALE if older than the max age}
- Gap: {only when Match is NONE: [NEEDS HUMAN INPUT] and what evidence would answer it}

#### E1
- File: {path relative to _shared/, e.g. policies/gitlab-handbook/security/isms.md}
- Section: {the heading the quote sits under, exactly as written; the page title for text above the first heading}
- URL: {the source URL from the file's first line}

> {exact quote of body text, copied word for word; never front matter such as title: or controlled_document:}
> {a quote over several lines starts every line with >}

#### E2
- File: {...}
- Section: {...}
- URL: {...}

> {one contiguous passage per E entry; for a second passage add another E entry, never join passages with "..."}
