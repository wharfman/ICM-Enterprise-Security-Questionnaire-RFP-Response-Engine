"""Eval: score a run's answers against GitLab's published CAIQ (the answer key).

Usage (from the workspace root):
    python _tools/score.py <answers.md> [--key <answer-key.xlsx>]

<answers.md> is any file in the answer block format from _templates/answer-block.md: a
stage 03 draft (score the engine before human review) or a stage 05 final response.
Several files can be scored together by concatenating them first, e.g. all batch drafts.
Writes eval/results/<answers-file-stem>-scorecard.md and prints a summary.

Answers are matched on Question ID only. The key's "Not Applicable" equals "NA".

Why agreement is NOT the headline number: GitLab answered Yes to 260 of 283 questions,
so "always Yes" scores about 92%. The scorecard leads with what matters for a
zero-hallucination engine: unsupported answers, disagreements and gap handling.
"""

from __future__ import annotations

import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from caiq_common import ROOT, is_gap, load_caiq, md_cell, normalize_answer, parse_answer_blocks  # noqa: E402

DEFAULT_KEY = ROOT / "eval" / "answer-key" / "gitlab-com-caiq-v4.1.0-2026-10-06.xlsx"
RESULTS = ROOT / "eval" / "results"
PUBLIC_URL = re.compile(r"https?://(handbook\.gitlab\.com|about\.gitlab\.com|docs\.gitlab\.com|gitlab\.com|trust\.gitlab\.com)", re.I)


def pct(n: int, d: int) -> str:
    return f"{n}/{d} ({100 * n / d:.1f}%)" if d else f"{n}/0"


def main() -> None:
    args = sys.argv[1:]
    key_path = DEFAULT_KEY
    if "--key" in args:
        i = args.index("--key")
        key_path = Path(args[i + 1])
        del args[i : i + 2]
    if len(args) != 1:
        sys.exit(__doc__)
    answers_path = Path(args[0])

    key = load_caiq(key_path)
    ours = parse_answer_blocks(answers_path.read_text(encoding="utf-8"))
    has_citations = any("citations" in b for b in ours.values())

    rows, per_domain = [], OrderedDict()
    for k in key.questions:
        b = ours.get(k.id)
        r = {
            "id": k.id,
            "domain": k.domain_code,
            "key_answer": k.answer,
            "key_owner": k.ownership,
            "key_public": bool(PUBLIC_URL.search(k.description or "")),
            "present": b is not None,
        }
        if b is not None:
            r["gap"] = is_gap(b.get("answer", ""))
            r["answer"] = "" if r["gap"] else normalize_answer(b["answer"])
            r["owner"] = b.get("ownership", "").strip()
            r["cited"] = bool(b.get("citations", "").strip())
        rows.append(r)
        per_domain.setdefault(k.domain_code, []).append(r)

    present = [r for r in rows if r["present"]]
    answered = [r for r in present if not r["gap"]]
    gaps = [r for r in present if r["gap"]]
    agree = [r for r in answered if r["answer"] == r["key_answer"]]
    disagree = [r for r in answered if r["answer"] != r["key_answer"]]
    uncited = [r for r in answered if not r["cited"]] if has_citations else []
    owner_rows = [r for r in answered if r["owner"]]
    owner_agree = [r for r in owner_rows if r["owner"] == r["key_owner"]]
    gap_public = [r for r in gaps if r["key_public"]]
    gap_private = [r for r in gaps if not r["key_public"]]
    answered_private = [r for r in answered if not r["key_public"]]
    baseline_yes = [r for r in answered if r["key_answer"] == "Yes"]
    unknown_ids = sorted(set(ours) - {k.id for k in key.questions})

    out = [
        f"# Scorecard: {answers_path.name}",
        "",
        f"Answer key: `{key_path.name}` ({len(key.questions)} questions). Scored by _tools/score.py.",
        "",
        "## Headline",
        "",
        "| Metric | Result | Read it as |",
        "|--------|--------|------------|",
        f"| Questions scored | {pct(len(present), len(rows))} | Blocks found for key questions |",
        f"| Unsupported answers | {pct(len(uncited), len(answered)) if has_citations else 'n/a (no Citations fields)'} | Answered with no citation. Target: 0 |",
        f"| Disagreements with GitLab | {pct(len(disagree), len(answered))} | Suspected wrong answers. Check each below |",
        f"| Gaps flagged | {pct(len(gaps), len(present))} | Marked [NEEDS HUMAN INPUT] |",
        f"| Gaps where GitLab cites a public page | {pct(len(gap_public), len(gaps))} | Possible missed evidence in the handbook |",
        f"| Gaps where GitLab cites nothing public | {pct(len(gap_private), len(gaps))} | Expected: likely non-public evidence |",
        f"| Answered where GitLab cites nothing public | {pct(len(answered_private), len(answered))} | Verify our citations here first |",
        f"| Agreement on answered | {pct(len(agree), len(answered))} | Always-Yes baseline on the same set: {pct(len(baseline_yes), len(answered))} |",
        f"| Ownership agreement | {pct(len(owner_agree), len(owner_rows))} | Where we gave an ownership value |",
        "",
        "## By Domain",
        "",
        "| Domain | Questions | Answered | Gaps | Agree | Disagree | Uncited |",
        "|--------|-----------|----------|------|-------|----------|---------|",
    ]
    for code, rs in per_domain.items():
        a = [r for r in rs if r["present"] and not r["gap"]]
        out.append(
            f"| {code} | {len(rs)} | {len(a)} | {sum(1 for r in rs if r['present'] and r['gap'])} | "
            f"{sum(1 for r in a if r['answer'] == r['key_answer'])} | {sum(1 for r in a if r['answer'] != r['key_answer'])} | "
            f"{sum(1 for r in a if not r['cited']) if has_citations else 'n/a'} |"
        )

    def listing(title: str, items: list[dict], cols: list[tuple[str, str]]) -> None:
        out.extend(["", f"## {title} ({len(items)})", ""])
        if not items:
            out.append("None.")
            return
        out.append("| " + " | ".join(h for h, _ in cols) + " |")
        out.append("|" + "|".join("---" for _ in cols) + "|")
        out.extend("| " + " | ".join(md_cell({True: "Yes", False: "No"}.get(r.get(f, ""), r.get(f, ""))) for _, f in cols) + " |" for r in items)

    listing("Disagreements", disagree, [("ID", "id"), ("Ours", "answer"), ("GitLab", "key_answer"), ("Cited", "cited")])
    if has_citations:
        listing("Unsupported Answers", uncited, [("ID", "id"), ("Ours", "answer"), ("GitLab", "key_answer")])
    listing("Gaps Where GitLab Cites a Public Page", gap_public, [("ID", "id"), ("GitLab", "key_answer")])
    missing = [r for r in rows if not r["present"]]
    if missing:
        out.extend(["", f"## Not in Answers File ({len(missing)})", "", ", ".join(r["id"] for r in missing)])
    if unknown_ids:
        out.extend(["", f"## IDs Not in the Key ({len(unknown_ids)})", "", ", ".join(unknown_ids)])

    RESULTS.mkdir(parents=True, exist_ok=True)
    dest = RESULTS / f"{answers_path.stem}-scorecard.md"
    dest.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[6:17]))
    print(f"\nWrote {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
