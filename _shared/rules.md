# Rules

Hard rules for every stage. Stage contracts point here; they do not repeat these.

## Evidence

- Every factual claim traces to a file in `_shared/policies/` or `_shared/approved-answers/`. No source, no claim: write `[NEEDS HUMAN INPUT]`, exactly this text.
- Quote evidence word for word in the format of `_templates/evidence-entry.md`: file path, section heading and the source URL from the file's first line. One contiguous passage per entry; never join passages with "...".
- Answers cite evidence by its ID in the question's evidence entry (E1, E2).
- Never add facts, certifications, dates, numbers or commitments that are not in the evidence.
- Never promise future work, timelines or contractual terms unless the evidence states them.
- Evidence about a product outside the scope in `company-profile.md` does not answer a question.

## Factory and Product

- `_shared/` is the factory: permanent, changed only by deliberate human edits or `_tools/` scripts. Never write to it during a run.
- Each stage's `output/` is the product: one set per deal, named by client slug.
- Do not read other deals' outputs to learn patterns. Reusable answers live in `_shared/approved-answers/`.
- `eval/` holds the answer key. No stage ever reads it.

## Batches

- Stages 02 to 04 work one domain batch per session and load no other batch.

## Naming

- Folders and files: lowercase-with-hyphens, no spaces. Stage folders: `NN_kebab-name`. Python scripts: snake_case.
- Outputs: `[client-slug]-[artifact].md`; batched outputs: `[client-slug]-[domain-slug]-[artifact].md`, for example `acme-corp-iam-evidence.md`.
- Domain slugs: lowercase code, `&` becomes `-and-` (`A&A` is `a-and-a`, `I&S` is `i-and-s`).
- Placeholders: `{{SCREAMING_SNAKE_CASE}}`, filled by setup.

## Checks

- Each stage ends at its Check. A check that is not a person writes a check file beside the output: `[client-slug]-check.md`, or `[client-slug]-[domain-slug]-check.md` for a batch. First line `pass` or `fail: <why>`; second line the date and what was checked (for example `2026-12-05: 8 questions, 23 quotes`). A fail stops the run there.
