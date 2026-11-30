#!/usr/bin/env python3
"""Append one row to GROWTH_LEDGER.md. Opens the file in append mode only, so
existing rows can never be modified by this script."""

import argparse
import datetime as dt
from pathlib import Path

LEDGER = Path(__file__).resolve().parent.parent / "GROWTH_LEDGER.md"
STATUSES = {"DRAFTED", "APPROVED", "EXECUTED", "REJECTED", "FAILED"}
RESULTS = {"PENDING", "WINNER", "LOSER", "NEUTRAL"}


def clean(value: str) -> str:
    """Keep the Markdown table intact: no pipes, no newlines, no long dashes."""
    value = value.replace("|", "/").replace("\n", " ").replace("\r", " ")
    value = value.replace(chr(0x2014), "-").replace(chr(0x2013), "-")
    return " ".join(value.split()) or "-"


def main() -> None:
    p = argparse.ArgumentParser(description="Append a row to GROWTH_LEDGER.md")
    p.add_argument("--agent", required=True)
    p.add_argument("--task", required=True)
    p.add_argument("--action", required=True)
    p.add_argument("--status", required=True, type=str.upper, choices=sorted(STATUSES))
    p.add_argument("--result", default="PENDING", type=str.upper, choices=sorted(RESULTS))
    p.add_argument("--notes", default="-")
    p.add_argument("--date", default=dt.date.today().isoformat())
    a = p.parse_args()

    if not LEDGER.exists():
        raise SystemExit(f"Ledger not found: {LEDGER}")

    row = "| " + " | ".join(
        clean(x) for x in (a.date, a.agent, a.task, a.action, a.status, a.result, a.notes)
    ) + " |\n"

    text = LEDGER.read_text(encoding="utf-8")
    with LEDGER.open("a", encoding="utf-8") as f:
        if not text.endswith("\n"):
            f.write("\n")
        f.write(row)
    print(f"Logged: {row.strip()}")


if __name__ == "__main__":
    main()
