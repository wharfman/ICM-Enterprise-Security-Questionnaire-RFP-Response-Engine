"""Stage 05: write final answers into a copy of the client's CAIQ spreadsheet.

Usage (from the workspace root):
    python _tools/fill_caiq.py <source.xlsx> <final-response.md> [<out.xlsx>] [--allow-gaps]

<final-response.md> uses the answer block format in _templates/answer-block.md.
Also writes stages/05_assembly/output/<client-slug>-check.md (pass, or fail: <why>).
<out.xlsx> defaults to stages/05_assembly/output/<client-slug>-final-response.xlsx, where
<client-slug> is the part of the Markdown file name before "-final-response".

Refuses to write (exit 1) if any question is missing, has an answer or ownership outside
the sheet's dropdown values, or still says [NEEDS HUMAN INPUT]. --allow-gaps writes the
rest and leaves gap rows blank. Matches rows by Question ID, never by position.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from caiq_common import ROOT, is_gap, load_caiq, normalize_answer, parse_answer_blocks, write_check  # noqa: E402

OUT_DIR = ROOT / "stages" / "05_assembly" / "output"


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    allow_gaps = "--allow-gaps" in sys.argv
    if len(args) not in (2, 3):
        sys.exit(__doc__)
    src, md = Path(args[0]), Path(args[1])
    slug = md.stem.split("-final-response")[0]
    out = Path(args[2]) if len(args) == 3 else OUT_DIR / f"{slug}-final-response.xlsx"
    check = OUT_DIR / f"{slug}-check.md"
    if out.resolve() == src.resolve():
        sys.exit("Refusing to overwrite the source questionnaire")

    caiq = load_caiq(src)
    blocks = parse_answer_blocks(md.read_text(encoding="utf-8"))
    allowed_ans = caiq.allowed.get("answer")
    allowed_own = caiq.allowed.get("ownership")
    cols = caiq.columns

    errors, gaps, written = [], [], 0
    known = {q.id for q in caiq.questions}
    errors += [f"{qid}: not a question in the source" for qid in blocks if qid not in known]

    for q in caiq.questions:
        b = blocks.get(q.id)
        if b is None:
            errors.append(f"{q.id}: no answer block")
            continue
        if is_gap(b.get("answer", "")):
            gaps.append(q.id)
            continue
        answer = normalize_answer(b["answer"])
        owner = b.get("ownership", "").strip()
        if allowed_ans and answer not in allowed_ans:
            errors.append(f"{q.id}: answer {answer!r} not in {allowed_ans}")
        if owner and allowed_own and owner not in allowed_own:
            errors.append(f"{q.id}: ownership {owner!r} not in {allowed_own}")
        if errors and errors[-1].startswith(q.id):
            continue
        ws, r = caiq.sheet, q.row
        ws.cell(r, cols["answer"]).value = answer
        if "ownership" in cols:
            ws.cell(r, cols["ownership"]).value = owner or None
        if "description" in cols:
            ws.cell(r, cols["description"]).value = b.get("description") or None
        if "csc" in cols:
            ws.cell(r, cols["csc"]).value = b.get("csc") or None
        written += 1

    if gaps and not allow_gaps:
        errors.append(f"{len(gaps)} questions still say [NEEDS HUMAN INPUT]: {', '.join(gaps)}")
    if errors:
        write_check(check, f"{len(errors)} problems, first: {errors[0]}", f"{md.name} against {src.name}")
        print("NOT WRITTEN. Fix these first:", *errors, sep="\n  ")
        sys.exit(1)

    out.parent.mkdir(parents=True, exist_ok=True)
    caiq.workbook.save(out)
    write_check(check, f"{len(gaps)} questions left blank (--allow-gaps)" if gaps else None,
                f"{written} of {len(caiq.questions)} answers written to {out.name}")
    print(f"Wrote {written} of {len(caiq.questions)} answers to {out}")
    if gaps:
        print(f"Left blank ({len(gaps)} gaps): {', '.join(gaps)}")


if __name__ == "__main__":
    main()
