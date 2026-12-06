"""Deterministic checks for stage 02 (evidence) and stage 03 (drafts). Writes the stage check file.

Usage (from the workspace root):
    python _tools/verify_quotes.py evidence <evidence.md> <batch.md>
    python _tools/verify_quotes.py drafts <draft-answers.md> <evidence.md> <batch.md>

evidence mode (stage 02), per _templates/evidence-entry.md:
    - every question in the batch has exactly one entry, and no unknown IDs
    - Match is DIRECT, PARTIAL or NONE; NONE carries [NEEDS HUMAN INPUT], the others have quotes
    - every quoted File exists under _shared/, every quote appears word for word in it,
      its Section is a heading in that file, and its URL is that file's source URL

drafts mode (stage 03), per _templates/answer-block.md:
    - every question in the batch has an answer block
    - every answer uses an allowed value from the batch header and has a Status
    - every non-gap answer cites evidence IDs that exist for that question, and that
      question's evidence is not NONE

Word for word means: identical words in identical order. Whitespace, line breaks,
curly vs straight quotes and Markdown formatting (**, _, `, [text](url)) are ignored.
The check file goes beside the checked file: <client-slug>-<domain-slug>-check.md,
first line `pass` or `fail: <why>`. Exit code 0 on pass, 1 on fail.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from caiq_common import GAP_MARKER, ROOT, is_gap, normalize_answer, parse_answer_blocks, write_check  # noqa: E402

SHARED = ROOT / "_shared"
QID = r"[A-Z&]+-\d+\.\d+"
SOURCE_HEADER = re.compile(r"<!-- source: (\S+) ")


# ---------- text normalization ----------

def _plain(text: str) -> str:
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = text.replace(" ", " ")
    return re.sub(r"\s+", " ", text).strip().lower()


def _demarkdown(text: str) -> str:
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)  # links and images -> their text
    text = re.sub(r"[*_`]+", "", text)
    text = re.sub(r"^\s{0,3}(#{1,6}|[-*+]|\d+\.)\s+", "", text, flags=re.M)  # heading and list markers
    return text


def contains_quote(file_text: str, quote: str) -> bool:
    if _plain(quote) in _plain(file_text):
        return True
    return _plain(_demarkdown(quote)) in _plain(_demarkdown(file_text))


def headings(file_text: str) -> set[str]:
    found = {_plain(_demarkdown(m.group(1))) for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*\s*$", file_text, re.M)}
    title = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', file_text, re.M)
    if title:
        found.add(_plain(title.group(1)))
    return found


# ---------- parsing ----------

def batch_info(path: Path) -> tuple[list[str], list[str], list[str]]:
    text = path.read_text(encoding="utf-8")
    ids = re.findall(rf"^\|\s*({QID})\s*\|", text, re.M)
    answers = re.search(r"Answer \(one of\):\s*([^.]+)\.", text)
    owners = re.search(r"Ownership \(one of\):\s*([^.]+)\.", text)
    split = lambda m: [v.strip() for v in m.group(1).split(",")] if m else []
    return ids, split(answers), split(owners)


def parse_evidence(text: str) -> dict[str, dict]:
    """{qid: {"fields": {...}, "evidence": {"E1": {"file","section","url","quote"}}}}"""
    out: dict[str, dict] = {}
    q = e = None
    for line in text.splitlines():
        m = re.match(rf"^###\s+({QID})\s*$", line)
        if m:
            if m.group(1) in out:
                out[m.group(1)]["duplicate"] = True
            q = out.setdefault(m.group(1), {"fields": {}, "evidence": {}})
            e = None
            continue
        m = re.match(r"^####\s+(E\d+)\s*$", line)
        if m and q is not None:
            e = q["evidence"].setdefault(m.group(1), {"file": "", "section": "", "url": "", "quote": ""})
            continue
        if line.startswith("#"):
            if line.startswith(("# ", "## ")):  # a new top-level section ends the entry
                q = e = None
            continue
        if q is None:
            continue
        m = re.match(r"^\s*-\s+(Match|Approved answer|Gap|File|Section|URL):\s*(.*)$", line)
        if m:
            key, val = m.group(1).lower(), m.group(2).strip()
            if e is not None and key in ("file", "section", "url"):
                e[key] = val
            elif e is None:
                q["fields"][key] = val
            continue
        if e is not None and line.startswith(">"):
            e["quote"] += " " + line[1:].strip()
    return out


# ---------- checks ----------

def check_evidence(evidence_path: Path, batch_path: Path) -> list[str]:
    ids, _, _ = batch_info(batch_path)
    entries = parse_evidence(evidence_path.read_text(encoding="utf-8"))
    errs = [f"{qid}: no evidence entry" for qid in ids if qid not in entries]
    errs += [f"{qid}: not in the batch" for qid in entries if qid not in ids]
    errs += [f"{qid}: more than one entry" for qid, q in entries.items() if q.get("duplicate")]
    cache: dict[Path, str] = {}
    for qid, q in entries.items():
        match = q["fields"].get("match", "").upper()
        if match not in ("DIRECT", "PARTIAL", "NONE"):
            errs.append(f"{qid}: Match must be DIRECT, PARTIAL or NONE, got {match or 'nothing'!r}")
        if match == "NONE" and GAP_MARKER not in q["fields"].get("gap", ""):
            errs.append(f"{qid}: Match NONE needs a Gap line with {GAP_MARKER}")
        if match in ("DIRECT", "PARTIAL") and not q["evidence"]:
            errs.append(f"{qid}: Match {match} but no E entries")
        approved = q["fields"].get("approved answer", "none")
        if approved and not approved.lower().startswith("none"):
            ap = approved.split(" (")[0].strip()
            if not (SHARED / "approved-answers" / ap).is_file() and not (SHARED / ap).is_file():
                errs.append(f"{qid}: approved answer file not found: {ap}")
        for eid, ev in q["evidence"].items():
            where = f"{qid}/{eid}"
            path = (SHARED / ev["file"]).resolve()
            if not ev["file"] or SHARED.resolve() not in path.parents or not path.is_file():
                errs.append(f"{where}: file not found under _shared/: {ev['file']!r}")
                continue
            text = cache.setdefault(path, path.read_text(encoding="utf-8", errors="replace"))
            if not ev["quote"].strip():
                errs.append(f"{where}: empty quote")
            elif not contains_quote(text, ev["quote"]):
                errs.append(f"{where}: quote not found word for word in {ev['file']}")
            if _plain(_demarkdown(ev["section"])) not in headings(text):
                errs.append(f"{where}: section {ev['section']!r} is not a heading in {ev['file']}")
            src = SOURCE_HEADER.match(text)
            if src and not ev["url"].split("#")[0] == src.group(1):
                errs.append(f"{where}: URL should be {src.group(1)}")
    return errs


def check_drafts(drafts_path: Path, evidence_path: Path, batch_path: Path) -> list[str]:
    ids, allowed_ans, allowed_own = batch_info(batch_path)
    blocks = parse_answer_blocks(drafts_path.read_text(encoding="utf-8"))
    entries = parse_evidence(evidence_path.read_text(encoding="utf-8"))
    errs = [f"{qid}: no answer block" for qid in ids if qid not in blocks]
    errs += [f"{qid}: not in the batch" for qid in blocks if qid not in ids]
    for qid, b in blocks.items():
        if not b.get("status"):
            errs.append(f"{qid}: no Status")
        if is_gap(b.get("answer", "")):
            continue
        answer = normalize_answer(b["answer"])
        if allowed_ans and answer not in allowed_ans:
            errs.append(f"{qid}: answer {answer!r} not in {allowed_ans}")
        owner = b.get("ownership", "").strip()
        if owner and allowed_own and owner not in allowed_own:
            errs.append(f"{qid}: ownership {owner!r} not in {allowed_own}")
        cited = re.findall(r"\bE\d+\b", b.get("citations", ""))
        q = entries.get(qid)
        if not cited:
            errs.append(f"{qid}: answered without citations")
        elif q is None:
            errs.append(f"{qid}: cites evidence but the evidence file has no entry")
        else:
            if q["fields"].get("match", "").upper() == "NONE":
                errs.append(f"{qid}: answered, but its evidence Match is NONE")
            errs += [f"{qid}: cites {c}, which is not in its evidence entry" for c in cited if c not in q["evidence"]]
    return errs


def main() -> None:
    mode, files = (sys.argv[1] if len(sys.argv) > 1 else ""), [Path(a) for a in sys.argv[2:]]
    if mode == "evidence" and len(files) == 2:
        target, errs = files[0], check_evidence(*files)
        stem = target.stem.removesuffix("-evidence")
    elif mode == "drafts" and len(files) == 3:
        target, errs = files[0], check_drafts(*files)
        stem = target.stem.removesuffix("-draft-answers")
    else:
        sys.exit(__doc__)
    check = target.parent / f"{stem}-check.md"
    if errs:
        write_check(check, f"{len(errs)} problems, first: {errs[0]}")
        print(f"FAIL ({len(errs)}):", *errs, sep="\n  ")
        print(f"Wrote {check}")
        sys.exit(1)
    write_check(check, None)
    print(f"PASS: {target.name}\nWrote {check}")


if __name__ == "__main__":
    main()
