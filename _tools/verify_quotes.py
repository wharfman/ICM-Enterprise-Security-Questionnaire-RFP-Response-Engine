"""Stage 02 check: every quote in an evidence file is real. Writes the stage check file.

Usage (from the workspace root):
    python _tools/verify_quotes.py <evidence.md> <batch.md>

Checks, per _templates/evidence-entry.md:
    - every question in the batch has exactly one entry, and no unknown IDs
    - Match is DIRECT, PARTIAL or NONE; NONE carries [NEEDS HUMAN INPUT], the others have quotes
    - every quoted File exists under _shared/, every quote appears word for word in its
      body text (not its front matter), it sits under its named Section (that heading and
      its subsections, or the page title for text above the first heading), and its URL
      is that file's source URL
    - inside an entry, every non-blank line is a heading, a field (- Name: value) or a
      quote line starting with >, so no quote line or note is silently skipped

Word for word means: identical words in identical order. Whitespace, line breaks,
curly vs straight quotes and Markdown formatting (**, _, `, [text](url)) are ignored.
Writes <client-slug>-<domain-slug>-check.md beside the evidence file, first line
`pass` or `fail: <why>`. Exit code 0 on pass, 1 on fail.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from caiq_common import GAP_MARKER, ROOT, write_check  # noqa: E402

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


def body_text(file_text: str) -> str:
    """The page without its source header and front matter: only body text is quotable."""
    file_text = re.sub(r"^<!-- source:.*?-->\n", "", file_text)
    return re.sub(r"^---\n.*?\n---\n", "", file_text, count=1, flags=re.S)


def contains_quote(file_text: str, quote: str) -> bool:
    file_text = body_text(file_text)
    if _plain(quote) in _plain(file_text):
        return True
    return _plain(_demarkdown(quote)) in _plain(_demarkdown(file_text))


def section_spans(file_text: str) -> list[tuple[str, str]]:
    """(heading, text) for every section of the page body. A section runs from its heading to
    the next heading of the same or higher level, so it includes its subsections. The page
    title names the text above the first heading."""
    title = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', file_text, re.M)
    lines = body_text(file_text).splitlines()
    heads = [(i, len(m.group(1)), m.group(2)) for i, line in enumerate(lines)
             if (m := re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line))]
    first = heads[0][0] if heads else len(lines)
    spans = [(title.group(1) if title else "", "\n".join(lines[:first]))]
    for n, (i, level, name) in enumerate(heads):
        end = next((j for j, lv, _ in heads[n + 1:] if lv <= level), len(lines))
        spans.append((name, "\n".join(lines[i + 1:end])))
    return spans


def in_section(file_text: str, section: str, quote: str) -> str:
    """'' if the quote sits under the named section, else why not."""
    named = [t for h, t in section_spans(file_text) if _plain(_demarkdown(h)) == _plain(_demarkdown(section))]
    if not named:
        return f"section {section!r} is not a heading (or the page title) in"
    if any(contains_quote(t, quote) for t in named):
        return ""
    return f"quote does not sit under section {section!r} in"


# ---------- parsing ----------

def batch_ids(path: Path) -> list[str]:
    return re.findall(rf"^\|\s*({QID})\s*\|", path.read_text(encoding="utf-8"), re.M)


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
        m = re.match(r"^\s*-\s+(Match|Limits|Approved answer|Gap|File|Section|URL):\s*(.*)$", line)
        if m:
            key, val = m.group(1).lower(), m.group(2).strip()
            if e is not None and key in ("file", "section", "url"):
                e[key] = val
            elif e is None:
                q["fields"][key] = val
            continue
        if e is not None and line.startswith(">"):
            e["quote"] += " " + line[1:].strip()
        elif line.strip():
            q.setdefault("stray", []).append(line.strip()[:60])
    return out


# ---------- checks ----------

def check_evidence(evidence_path: Path, batch_path: Path) -> list[str]:
    ids = batch_ids(batch_path)
    entries = parse_evidence(evidence_path.read_text(encoding="utf-8"))
    errs = [f"{qid}: no evidence entry" for qid in ids if qid not in entries]
    errs += [f"{qid}: not in the batch" for qid in entries if qid not in ids]
    errs += [f"{qid}: more than one entry" for qid, q in entries.items() if q.get("duplicate")]
    errs += [f"{qid}: line is not a field or a quote line (quote lines start with >): {s!r}"
             for qid, q in entries.items() for s in q.get("stray", [])]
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
            elif why := in_section(text, ev["section"], ev["quote"]):
                errs.append(f"{where}: {why} {ev['file']}")
            src = SOURCE_HEADER.match(text)
            if src and not ev["url"].split("#")[0] == src.group(1):
                errs.append(f"{where}: URL should be {src.group(1)}")
    return errs


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    target, batch = Path(sys.argv[1]), Path(sys.argv[2])
    errs = check_evidence(target, batch)
    check = target.parent / f"{target.stem.removesuffix('-evidence')}-check.md"
    entries = parse_evidence(target.read_text(encoding="utf-8"))
    checked = f"{target.name}: {len(entries)} entries, {sum(len(q['evidence']) for q in entries.values())} quotes"
    if errs:
        write_check(check, f"{len(errs)} problems, first: {errs[0]}", checked)
        print(f"FAIL ({len(errs)}):", *errs, sep="\n  ")
        print(f"Wrote {check}")
        sys.exit(1)
    write_check(check, None, checked)
    print(f"PASS: {target.name}")
    print(f"Wrote {check}")


if __name__ == "__main__":
    main()
