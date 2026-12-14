"""The client's checks for the weekly report (Lab 3.2).

The client will run these before paying. They are skipped until report.py exists.
Do not change this file. Read it: it tells you exactly what "done" means.
Run: uv run pytest -q
"""

import csv
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if not (ROOT / "report.py").exists():
    pytest.skip("write report.py first (Lab 3.2)", allow_module_level=True)

from report import build_report, write_csv  # noqa: E402

TICKETS = json.loads((ROOT / "data/tagged_sample.json").read_text())
WEEK = "2026-12-07"   # a Monday


def row(rows, tag):
    return next(r for r in rows if r["tag"] == tag)


def test_one_row_per_tag_then_total():
    rows = build_report(TICKETS, WEEK)
    assert [r["tag"] for r in rows] == ["billing", "delivery", "account", "product", "other", "TOTAL"]


def test_counts_per_tag_and_priority():
    rows = build_report(TICKETS, WEEK)
    assert row(rows, "billing") == {"tag": "billing", "low": 4, "medium": 0, "high": 0, "urgent": 2, "total": 6}
    assert row(rows, "TOTAL") == {"tag": "TOTAL", "low": 4, "medium": 3, "high": 5, "urgent": 3, "total": 15}


def test_week_is_monday_to_sunday_in_utc():
    # T-1006 is Sunday 6 Dec 22:15 UTC and T-1022 is Monday 14 Dec 00:10 UTC: both outside.
    # T-1021 is Sunday 13 Dec 23:30 UTC: inside.
    def only(tid):
        return [t for t in TICKETS if t["id"] == tid]
    assert row(build_report(only("T-1006"), WEEK), "TOTAL")["total"] == 0
    assert row(build_report(only("T-1022"), WEEK), "TOTAL")["total"] == 0
    assert row(build_report(only("T-1021"), WEEK), "TOTAL")["total"] == 1


def test_tags_with_no_tickets_still_show_zero():
    rows = build_report([], WEEK)
    assert all(r["total"] == 0 for r in rows) and len(rows) == 6


def test_week_must_start_on_monday():
    with pytest.raises(ValueError):
        build_report(TICKETS, "2026-12-08")


def test_csv_opens_in_excel(tmp_path):
    out = tmp_path / "report.csv"
    write_csv(build_report(TICKETS, WEEK), str(out))
    with open(out, newline="") as f:
        lines = list(csv.reader(f))
    assert lines[0] == ["tag", "low", "medium", "high", "urgent", "total"]
    assert lines[-1] == ["TOTAL", "4", "3", "5", "3", "15"]


def test_command_line():
    result = subprocess.run([sys.executable, "report.py", "data/tagged_sample.json", WEEK],
                            cwd=ROOT, capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stderr
    assert (ROOT / f"output/report-{WEEK}.csv").exists()
    for urgent in ["T-1010", "T-1012", "T-1014"]:
        assert urgent in result.stdout
