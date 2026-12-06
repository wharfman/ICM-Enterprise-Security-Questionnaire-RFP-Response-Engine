# Security Questionnaire & RFP Response Engine

Turns a customer's security questionnaire or RFP into a sourced, reviewed response; the test bed is GitLab.com answering the CSA CAIQ v4.1 from GitLab's public handbook.

## Where things live

| Folder | What it holds |
|--------|---------------|
| `stages/` | The pipeline, in execution order: `01_intake` to `05_assembly` |
| `_shared/` | Factory: rules, voice, company profile, review rules, policies, frameworks |
| `_templates/` | Blank starters: answer block, review flag. New work is a copy, not a blank page |
| `_tools/` | Scripts the stages call, run from the workspace root (see `_tools/README.md`) |
| `setup/` | One-time factory configuration |
| `eval/` | Test harness with the answer key. No stage ever reads it |

## Route by what just happened

| If | Go to | Then stop at |
|----|-------|--------------|
| A new questionnaire arrived | [01_intake](stages/01_intake/CONTEXT.md) | Its check |
| A stage's check passed and the person said go on | The next numbered stage. Stages 02 to 04 run once per domain batch: take one batch through 04, then start 02 for the next batch in the order of `stages/01_intake/output/[client-slug]-questions.md`. Run 04 merge and 05 only once every batch has passed 04 | That stage's check |
| A reviewer wants to start | Any `stages/04_compliance-review/output/batches/*-flags.md` whose batch check passed: fill each Decision (approve, edit with new text, or decline) | Every Decision in that file filled |
| An evidence file has a "Map additions" section | A person reviews it and edits `_shared/frameworks/ccm-v4.1-domain-map.md` | The map updated, or the additions declined |
| Someone asks for status | Scan every `stages/*/output/**/*-check.md` | Per stage and batch: pass, fail, pending (output started, no passing check) or not started |
| Setting up for a new company | [questionnaire](setup/questionnaire.md), answers written to `_shared/` | All placeholders filled |
| The handbook snapshot is missing or stale | `python _tools/ingest_handbook.py` | The printed file count |
| A run is finished and a human wants a score | [eval](eval/CONTEXT.md) | The scorecard |

## The one rule

Nothing moves to the next stage until the last one's check passes.

## Review between stages

- After each stage's check passes, stop. Show the person the output and its check, and wait. Go on only when they say so, or when their request already named the stages to run (for example "run BCR through 02 to 04").
- The person may edit any output in place; the next stage reads what is there, edits included. After an edit, rerun that stage's check before going on.
