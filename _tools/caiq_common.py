"""Shared helpers for the CAIQ scripts (stage 01 parser, stage 05 writer, eval scorer).

Columns are found by header text, never by fixed position, so a CAIQ export with
reordered or extra columns still parses. Questions are always keyed by Question ID.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
GAP_MARKER = "[NEEDS HUMAN INPUT]"
QUESTION_ID = re.compile(r"^[A-Z&]+-\d+\.\d+$")

# Header text (lowercased, whitespace collapsed) -> our field name. Prefix match.
HEADERS = {
    "question id": "id",
    "question": "question",
    "csp caiq answer": "answer",
    "ssrm control ownership": "ownership",
    "csp implementation description": "description",
    "csc responsibilities": "csc",
    "ccm control id": "control_id",
    "ccm control specification": "control_spec",
    "ccm control title": "control_title",
    "ccm domain title": "domain_title",
}
# Fields that carry forward from the row above when blank (control rows span several questions).
CARRY = ("control_id", "control_spec", "control_title", "domain_title")

ANSWER_ALIASES = {"yes": "Yes", "no": "No", "na": "NA", "n/a": "NA", "not applicable": "NA"}


@dataclass
class Question:
    id: str
    row: int
    question: str
    domain_code: str
    domain_title: str = ""
    control_id: str = ""
    control_title: str = ""
    control_spec: str = ""
    answer: str = ""
    ownership: str = ""
    description: str = ""
    csc: str = ""


@dataclass
class Caiq:
    path: Path
    workbook: openpyxl.Workbook
    sheet: object
    header_row: int
    columns: dict[str, int]  # field -> 1-based column index
    questions: list[Question]
    allowed: dict[str, list[str]] = field(default_factory=dict)  # field -> dropdown values


def _norm(text) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()


def domain_slug(code: str) -> str:
    """A&A -> a-and-a, I&S -> i-and-s, IAM -> iam."""
    return code.lower().replace("&", "-and-")


def normalize_answer(value) -> str:
    return ANSWER_ALIASES.get(_norm(value).lower(), _norm(value))


def _find_columns(ws) -> tuple[int, dict[str, int]]:
    for r in range(1, 11):
        found = {}
        for c in range(1, ws.max_column + 1):
            text = _norm(ws.cell(r, c).value).lower()
            for prefix, name in HEADERS.items():
                # "question" must match exactly; it is a prefix of "question id".
                hit = text == prefix if name == "question" else text.startswith(prefix)
                if hit and name not in found:
                    found[name] = c
        if {"id", "question", "answer"} <= found.keys():
            return r, found
    raise ValueError("No CAIQ header row (Question ID / Question / CSP CAIQ Answer) in the first 10 rows")


def _find_sheet(wb):
    for ws in wb.worksheets:
        try:
            _find_columns(ws)
            return ws
        except ValueError:
            continue
    raise ValueError(f"No sheet with a CAIQ header row. Sheets: {wb.sheetnames}")


def _dropdowns(ws, columns: dict[str, int]) -> dict[str, list[str]]:
    letters = {openpyxl.utils.get_column_letter(c): name for name, c in columns.items()}
    allowed = {}
    for dv in ws.data_validations.dataValidation:
        if dv.type != "list" or not dv.formula1:
            continue
        col = re.match(r"[A-Z]+", str(dv.sqref).split()[0])
        if col and col.group(0) in letters:
            allowed[letters[col.group(0)]] = [v.strip() for v in dv.formula1.strip('"').split(",")]
    return allowed


def load_caiq(path: str | Path) -> Caiq:
    path = Path(path)
    wb = openpyxl.load_workbook(path)
    ws = _find_sheet(wb)
    header_row, cols = _find_columns(ws)
    questions, carried = [], {k: "" for k in CARRY}
    for r in range(header_row + 1, ws.max_row + 1):
        values = {name: ws.cell(r, c).value for name, c in cols.items()}
        for k in CARRY:
            if k in cols and _norm(values.get(k)):
                carried[k] = str(values[k]).strip()
        qid = _norm(values.get("id"))
        if not QUESTION_ID.match(qid):
            continue
        questions.append(Question(
            id=qid,
            row=r,
            question=str(values.get("question") or "").strip(),
            domain_code=qid.split("-")[0],
            answer=normalize_answer(values.get("answer")),
            ownership=_norm(values.get("ownership")),
            description=str(values.get("description") or "").strip(),
            csc=str(values.get("csc") or "").strip(),
            **carried,
        ))
    ids = [q.id for q in questions]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        raise ValueError(f"Duplicate Question IDs: {sorted(dupes)}")
    return Caiq(path, wb, ws, header_row, cols, questions, _dropdowns(ws, cols))


# ---------------------------------------------------------------------------
# Answer blocks: the Markdown format stages 03 to 05 write (defined in
# _templates/answer-block.md). One block per question:
#
#   ### A&A-01.1
#   - Answer: Yes
#   - Ownership: CSP-owned
#   - Description: free text, may continue
#     on following lines
#   - CSC Responsibilities: ...
#   - Status: DRAFTED
#   - Citations: ...
# ---------------------------------------------------------------------------

BLOCK_HEAD = re.compile(r"^#{2,4}\s+([A-Z&]+-\d+\.\d+)\b")
FIELD_LINE = re.compile(r"^\s*[-*]\s+([A-Za-z][A-Za-z /]*?):\s?(.*)$")
FIELD_KEYS = {
    "answer": "answer",
    "ownership": "ownership",
    "description": "description",
    "implementation description": "description",
    "csc responsibilities": "csc",
    "status": "status",
    "citations": "citations",
}


def parse_answer_blocks(markdown: str) -> dict[str, dict[str, str]]:
    """Return {question_id: {field: value}}. Unknown fields are ignored."""
    blocks: dict[str, dict[str, str]] = {}
    current, key = None, None
    for line in markdown.splitlines():
        head = BLOCK_HEAD.match(line)
        if head:
            current, key = blocks.setdefault(head.group(1), {}), None
            continue
        if current is None:
            continue
        if line.startswith("#"):
            current, key = None, None
            continue
        m = FIELD_LINE.match(line)
        if m and m.group(1).strip().lower() in FIELD_KEYS:
            key = FIELD_KEYS[m.group(1).strip().lower()]
            current[key] = m.group(2).strip()
        elif key and line.strip():
            current[key] = (current[key] + "\n" + line.strip()).strip()
        elif not line.strip():
            key = None
    return blocks


def is_gap(value: str) -> bool:
    return not value or GAP_MARKER in value


def write_check(path: Path, failure: str | None, checked: str = "") -> None:
    """Write a stage check file (see _shared/rules.md): line 1 `pass` or `fail: <why>`,
    line 2 today's date and what was checked."""
    path.parent.mkdir(parents=True, exist_ok=True)
    first = "pass" if failure is None else f"fail: {failure}"
    second = f"{date.today().isoformat()}: {checked}" if checked else date.today().isoformat()
    path.write_text(f"{first}\n{second}\n", encoding="utf-8")


def md_cell(text: str) -> str:
    """Make text safe for one Markdown table cell without changing its words."""
    return str(text).replace("|", "\\|").replace("\r", "").replace("\n", "<br>")
