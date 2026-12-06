# Security Questionnaire & RFP Response Engine

An ICM workspace that turns an incoming vendor security questionnaire or RFP into a sourced, reviewed response. Each stage does one job. A human reviews every stage output before the next stage runs.

Current test bed: GitLab (product scope: GitLab.com SaaS) answering the CSA CAIQ v4.1, using GitLab's public handbook as the knowledge base.

## Folder Map

```
CLAUDE.md                  Layer 0: this file (always loaded)
CONTEXT.md                 Layer 1: task routing (read on entry)
requirements.txt           Python dependencies for all scripts
setup/
  questionnaire.md         One-time onboarding
  handbook-sources.txt     Pinned handbook commit and paths to copy
_config/                   Layer 3: company profile, answer style, review rules
shared/                    Layer 3: permanent knowledge base
  policies/                Source-of-truth policies (gitlab-handbook/ is generated, not committed)
  approved-answers/        Previously approved answers
  frameworks/              CCM / CAIQ files (not committed) and ccm-v4.1-domain-map.md
stages/
  01-intake/               Parse the questionnaire (script) and split it into domain batches
  02-evidence-lookup/      Find evidence for each question. No drafting.
  03-drafting/             Draft answers from the evidence only
  04-compliance-review/    Audit answers, collect edge cases in one review file
  05-assembly/             Apply human decisions, build the final response
_tools/                    All scripts (see Scripts below)
eval/                      Test harness. OFF LIMITS to every stage (see Ground Rules)
```

Each stage folder holds `CONTEXT.md` (Layer 2: the stage contract), `references/` (Layer 3: stage-only reference) and `output/` (Layer 4: per-deal artifacts).

## Context Layers

| Layer | File | Question it answers |
|-------|------|---------------------|
| 0 | CLAUDE.md | Where am I? |
| 1 | CONTEXT.md | Where do I go? |
| 2 | stages/NN-name/CONTEXT.md | What do I do? |
| 3 | _config/, shared/, stages/*/references/ | What rules and facts apply? |
| 4 | stages/*/input/, stages/*/output/ | What am I working with? |

## Naming

- Folders and files: lowercase-with-hyphens, no spaces. Python scripts use snake_case.
- Stage folders: zero-padded prefix `01-`, `02-`, ...
- Placeholders: `{{SCREAMING_SNAKE_CASE}}`.
- Output artifacts: `[client-slug]-[artifact-type].md`. Batched artifacts: `[client-slug]-[domain-code]-[artifact-type].md`, for example `acme-corp-iam-evidence.md`.
- Gap marker: `[NEEDS HUMAN INPUT]`, exactly this text, everywhere.

## Ground Rules

- `_config/` and `shared/` are the factory: permanent, changed only by deliberate human edits or setup scripts. `stages/*/output/` is the product: one set per deal. Never write to `_config/` or `shared/` during a run.
- Every factual claim must trace to a file in `shared/`. No source, no claim: write `[NEEDS HUMAN INPUT]`.
- Load only the files listed in the current stage's Inputs table.
- Work one domain batch per session in stages 02 to 04. Do not load other batches.
- Do not read other deals' outputs to learn patterns. Reusable answers live in `shared/approved-answers/`.
- Never read anything in `eval/` while running a stage. It holds the answer key; reading it invalidates the test.

## Scripts

All scripts live in `_tools/`, run from the workspace root. Stage contracts name the exact command in their Process steps.

| Script | Used by | Does |
|--------|---------|------|
| ingest_handbook.py | setup | Rebuilds `shared/policies/gitlab-handbook/` from the pinned commit |
| parse_caiq.py | 01-intake | CAIQ xlsx to question list and domain batches |
| fill_caiq.py | 05-assembly | Final answers into a copy of the CAIQ xlsx |
| score.py | eval (human only) | Scores an answers file against the answer key |
| caiq_common.py | the scripts above | Shared CAIQ helpers; not run directly |

## Trigger Keywords

- `setup`: read `setup/questionnaire.md`, ask all questions at once, fill the placeholders in `_config/`, confirm none remain.
- `status`: scan `stages/*/output/` for a given client slug and show each stage (and batch) as COMPLETE or PENDING.

## Routing

| Task | Go to |
|------|-------|
| Start or continue a deal | CONTEXT.md |
| First-time onboarding | setup/questionnaire.md |
| Rebuild the handbook snapshot | `python _tools/ingest_handbook.py` |
| Score a finished run | eval/CONTEXT.md (human-initiated only) |
