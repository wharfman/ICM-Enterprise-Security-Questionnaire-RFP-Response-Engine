# Tools

Standard-library Python 3 plus `openpyxl` (`pip install -r requirements.txt`). Run every command from the workspace root. Scripts do only mechanical work: spreadsheets in and out, the quote check, and scoring. Finding evidence and writing answers is the agent's job, guided by the stage contracts.

| Script | Used by | Does |
|--------|---------|------|
| ingest_handbook.py | setup | Rebuilds `_shared/policies/gitlab-handbook/` from the commit pinned in `setup/handbook-sources.txt` |
| parse_caiq.py | 01_intake | CAIQ xlsx to question list and domain batches; writes the stage's check file |
| verify_quotes.py | 02_evidence-lookup | Confirms every quote, section and URL in an evidence file matches its source file; writes the check file |
| fill_caiq.py | 05_assembly | Final answers into a copy of the CAIQ xlsx; writes the stage's check file |
| score.py | eval (human only) | Scores an answers file against the answer key |
| caiq_common.py | the scripts above | Shared CAIQ helpers; not run directly |
