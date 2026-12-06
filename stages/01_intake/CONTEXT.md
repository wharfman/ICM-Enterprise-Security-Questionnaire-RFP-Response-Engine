# 01_intake - parse and batch the questionnaire

One job: turn the customer's raw questionnaire into a numbered question list split into domain batches. Answer nothing.

## Inputs

- Working (this run): `input/[client-slug]-*` (the customer's questionnaire file)
- Reference (every run): `../../_shared/rules.md` (Naming section)

Do NOT load: `../../_shared/policies/`, any other stage's folder, `../../eval/`.

## Process

1. Stop and ask if any of these is missing: client name (derive the client slug), due date, questionnaire type and framework (for example CAIQ v4.1), and the file saved in `input/` with the client slug in its name.
2. CAIQ spreadsheet: run `python _tools/parse_caiq.py stages/01_intake/input/<file>.xlsx <client-slug>`. It writes the question list, one batch per domain and the check file. Never parse a spreadsheet by reading it yourself.
3. Any other format: parse by hand into the same files. Give every question a stable ID (keep the customer's numbering), copy it verbatim with section, answer type and limit, split compound questions into parts (Q12a, Q12b), and list anything unparseable under an Issues heading.

## Outputs

- `[client-slug]-questions.md` -> `output/`
- `[client-slug]-[domain-slug].md` (one per domain) -> `output/batches/`

## Check

`_tools/parse_caiq.py` confirms the totals: source rows = parsed questions = batched questions. It writes `output/[client-slug]-check.md`, first line `pass` or `fail: <why>`. For a hand-parsed questionnaire, a person compares the counts and writes the same file.
