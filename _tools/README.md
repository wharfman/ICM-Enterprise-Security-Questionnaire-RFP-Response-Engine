# Tools

Standard-library Python 3 plus `openpyxl` (`pip install -r requirements.txt`). Run every command from the workspace root. Stage contracts name the exact command in their Process steps.

| Script | Used by | Does |
|--------|---------|------|
| ingest_handbook.py | setup | Rebuilds `_shared/policies/gitlab-handbook/` from the commit pinned in `setup/handbook-sources.txt` |
| parse_caiq.py | 01_intake | CAIQ xlsx to question list and domain batches; writes the stage's check file |
| search_handbook.py | 02_evidence-lookup | Ranks policy sections for a question or a whole batch; writes the batch's candidates file |
| verify_quotes.py | 02_evidence-lookup, 03_drafting | Checks quotes, sections and URLs against the files (evidence) and citations against the evidence (drafts); writes the check file |
| fill_caiq.py | 05_assembly | Final answers into a copy of the CAIQ xlsx; writes the stage's check file |
| score.py | eval (human only) | Scores an answers file against the answer key |
| caiq_common.py | the scripts above | Shared CAIQ helpers; not run directly |
