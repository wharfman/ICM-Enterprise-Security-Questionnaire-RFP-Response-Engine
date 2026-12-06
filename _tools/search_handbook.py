"""Search the policy library by section, so stage 02 reads a few passages, not the whole handbook.

Usage (from the workspace root):
    python _tools/search_handbook.py "<query>" [--domain IAM] [--top 5]
    python _tools/search_handbook.py --batch <batch.md> [--top 5]

Query mode prints the best-matching sections for one question. Batch mode searches every
question in a stage 01 batch (question text plus its CCM control title) and writes
stages/02_evidence-lookup/output/<client-slug>-<domain-slug>-candidates.md.

Every Markdown file under _shared/policies/ is split into sections at its headings and
ranked with BM25. Results are one per file (its best section first). --domain (implied in batch mode) boosts files listed for that domain, and
the Cross-Domain list, in _shared/frameworks/ccm-v4.1-domain-map.md. Boosted, never filtered:
the map gives starting points, not limits.

Each hit gives the File (relative to _shared/), Section and URL exactly as the evidence
template wants them, plus a short excerpt. Candidates are leads, not evidence: open the
section and quote it word for word. Deterministic: same library, same query, same result.
"""

from __future__ import annotations

import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I drops the script dir from sys.path
from caiq_common import ROOT, domain_slug  # noqa: E402

SHARED = ROOT / "_shared"
POLICIES = SHARED / "policies"
HANDBOOK = POLICIES / "gitlab-handbook"
DOMAIN_MAP = SHARED / "frameworks" / "ccm-v4.1-domain-map.md"
OUT = ROOT / "stages" / "02_evidence-lookup" / "output"
BOOST = 2.0
K1, B = 1.5, 0.75
STOP = set("""a an and are as at be been by can do does for from has have how if in into is it its
of on or our that the their them then there these this those to was were what when where which who
will with within your you all any each other such than not no yes are is be being upon per via""".split())


def tokens(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if len(t) > 1 and t not in STOP]


def strip_noise(text: str) -> str:
    text = re.sub(r"^<!-- source:.*?-->\n", "", text)
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)  # frontmatter (title read separately)
    text = re.sub(r"\{\{[<%].*?[>%]\}\}", " ", text)  # Hugo shortcodes
    return text


def sections(path: Path) -> list[dict]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    url = re.match(r"<!-- source: (\S+) ", raw)
    title = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', raw, re.M)
    title = title.group(1).strip() if title else path.stem
    body = strip_noise(raw)
    out, heading, buf = [], title, []
    for line in body.splitlines():
        h = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if h:
            if "".join(buf).strip():
                out.append((heading, "\n".join(buf)))
            heading, buf = h.group(1).strip(), []
        else:
            buf.append(line)
    if "".join(buf).strip():
        out.append((heading, "\n".join(buf)))
    rel = path.relative_to(SHARED).as_posix()
    return [
        {"file": rel, "section": h, "url": url.group(1) if url else "", "title": title, "text": t,
         "tokens": tokens(f"{title} {h} {h} {t}")}
        for h, t in out
    ]


def load_library() -> list[dict]:
    if not HANDBOOK.exists():
        sys.exit("No handbook snapshot. Run: python _tools/ingest_handbook.py")
    docs = []
    for p in sorted(POLICIES.rglob("*.md")):
        if p.name == "INDEX.md":
            continue
        docs.extend(sections(p))
    return docs


def domain_prefixes(code: str | None) -> list[str]:
    if not code or not DOMAIN_MAP.exists():
        return []
    text = DOMAIN_MAP.read_text(encoding="utf-8")
    cross = re.search(r"## Cross-Domain.*?\n(.*?)\n## ", text, re.S)
    paths = re.findall(r"^- (\S+)", cross.group(1), re.M) if cross else []
    row = re.search(rf"^\|\s*{re.escape(code)}\s*\|[^|]*\|[^|]*\|([^|]*)\|", text, re.M)
    if not row:
        sys.exit(f"Domain {code!r} is not in {DOMAIN_MAP.name}")
    for part in row.group(1).split(";"):
        part = re.sub(r"\(.*?\)", "", part).strip()
        if part:
            paths.append(part)
    return ["policies/gitlab-handbook/" + p for p in paths]


class Index:
    def __init__(self, docs: list[dict]):
        self.docs = docs
        self.tf = [Counter(d["tokens"]) for d in docs]
        self.len = [len(d["tokens"]) or 1 for d in docs]
        self.avg = sum(self.len) / len(self.len)
        df = Counter(t for c in self.tf for t in c)
        n = len(docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def search(self, query: str, prefixes: list[str], top: int) -> list[tuple[float, dict]]:
        q = set(tokens(query))
        scored = []
        for i, d in enumerate(self.docs):
            tf = self.tf[i]
            s = sum(
                self.idf[t] * tf[t] * (K1 + 1) / (tf[t] + K1 * (1 - B + B * self.len[i] / self.avg))
                for t in q if t in tf
            )
            if s <= 0:
                continue
            if any(d["file"] == p or (p.endswith("/") and d["file"].startswith(p)) for p in prefixes):
                s *= BOOST
            scored.append((s, d))
        scored.sort(key=lambda x: (-x[0], x[1]["file"], x[1]["section"]))
        # One hit per file: its best section leads, other matching sections are listed with it.
        best: dict[str, tuple[float, dict]] = {}
        for s, d in scored:
            if d["file"] in best:
                best[d["file"]][1].setdefault("also", []).append(d["section"])
            else:
                best[d["file"]] = (s, dict(d))
        return list(best.values())[:top]


def excerpt(text: str, query: str, words: int = 35) -> str:
    q = set(tokens(query))
    w = re.sub(r"\s+", " ", re.sub(r"[*_`>|#]", " ", text)).split()
    if len(w) <= words:
        return " ".join(w)
    hits = [1 if re.sub(r"[^a-z0-9]", "", x.lower()) in q else 0 for x in w]
    best = max(range(len(w) - words + 1), key=lambda i: (sum(hits[i : i + words]), -i))
    return ("... " if best else "") + " ".join(w[best : best + words]) + " ..."


def render(hits: list[tuple[float, dict]], query: str) -> list[str]:
    lines = []
    for n, (score, d) in enumerate(hits, 1):
        lines += [
            f"{n}. score {score:.1f}",
            f"   - File: {d['file']}",
            f"   - Section: {d['section']}",
            f"   - URL: {d['url']}",
            f"   - Excerpt: {excerpt(d['text'], query)}",
        ]
        if d.get("also"):
            lines.append(f"   - Also matches: {'; '.join(d['also'][:4])}")
    return lines or ["No matches."]


def batch_mode(batch: Path, top: int) -> None:
    text = batch.read_text(encoding="utf-8")
    head = re.match(r"^# (\S+): (\S+) ", text)
    if not head:
        sys.exit(f"{batch} does not look like a stage 01 batch file")
    slug, code = head.group(1), head.group(2)
    controls = dict(re.findall(r"^\| ([A-Z&]+-\d+) \| ([^|]+) \|", text.split("## Controls Tested")[-1], re.M))
    rows = re.findall(r"^\| ([A-Z&]+-\d+\.\d+) \| ([A-Z&]+-\d+) \| (.+) \|$", text, re.M)
    index, prefixes = Index(load_library()), domain_prefixes(code)
    out = [
        f"# {slug}: {code} search candidates",
        "",
        f"Generated by _tools/search_handbook.py from `{batch.name}`; top {top} per question. "
        "Leads, not evidence: open each section and quote it word for word.",
    ]
    for qid, cid, question in rows:
        query = f"{question.replace('<br>', ' ')} {controls.get(cid, '')}"
        out += ["", f"## {qid}", ""] + render(index.search(query, prefixes, top), query)
    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / f"{slug}-{domain_slug(code)}-candidates.md"
    dest.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{len(rows)} questions searched -> {dest.relative_to(ROOT)}")


def main() -> None:
    args = sys.argv[1:]
    opt = lambda name, default: (args.pop(args.index(name) + 1), args.remove(name))[0] if name in args else default
    top = int(opt("--top", 0))
    domain = opt("--domain", None)
    batch = opt("--batch", None)
    if batch:
        batch_mode(Path(batch), top or 5)
    elif len(args) == 1:
        prefixes = domain_prefixes(domain.upper() if domain else None)
        print("\n".join(render(Index(load_library()).search(args[0], prefixes, top or 5), args[0])))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
