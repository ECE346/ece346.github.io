#!/usr/bin/env python3
"""Regenerate book/schedule.md from files/course_schedule.xlsx."""
import datetime
import subprocess
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
XLSX_PATH = ROOT / "files" / "course_schedule.xlsx"
MD_PATH = ROOT / "book" / "schedule.md"

HEADERS = ["Lsn", "Topic", "Reading", "Due"]


def cell_str(value):
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return str(value).strip()


def load_rows():
    wb = openpyxl.load_workbook(XLSX_PATH, data_only=True)
    ws = wb["Sheet1"] if "Sheet1" in wb.sheetnames else wb.worksheets[0]
    rows = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        values = [cell_str(v) for v in row[:4]]
        if any(values):
            rows.append(values)
    return rows


def last_updated():
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%cd", "--date=short", "--", str(XLSX_PATH)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        date_str = result.stdout.strip()
        if date_str:
            d = datetime.date.fromisoformat(date_str)
            return d.strftime("%d %b %Y")
    except Exception:
        pass
    return datetime.date.today().strftime("%d %b %Y")


def build_table(rows):
    widths = [len(h) for h in HEADERS]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))

    def fmt(cells):
        return "|" + "|".join(f" {c.ljust(w)} " for c, w in zip(cells, widths)) + "|"

    lines = [fmt(HEADERS)]
    align = ":" + "-" * (widths[0] - 1) if widths[0] > 1 else ":"
    lines.append(
        "|" + f" {align} |" + "|".join(f" {'-' * w} " for w in widths[1:]) + "|"
    )
    for row in rows:
        lines.append(fmt(row))
    return "\n".join(lines)


def main():
    rows = load_rows()
    table = build_table(rows)
    content = (
        "# \U0001f4c6 Course Schedule\n"
        "\n"
        "```{note}\n"
        "This schedule is subject to change as appropriate.\n"
        "```\n"
        f"**Last Updated: {last_updated()}**\n"
        "\n"
        f"{table}\n"
    )
    MD_PATH.write_text(content, encoding="utf-8", newline="\n")
    print(f"Wrote {MD_PATH} from {XLSX_PATH} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
