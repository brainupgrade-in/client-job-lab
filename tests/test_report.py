import pytest

from report import build_report


def test_build_report_rejects_non_monday():
    with pytest.raises(ValueError):
        build_report([], "2026-12-08")


def test_build_report_empty_week_has_all_tags_and_total():
    rows = build_report([], "2026-12-07")
    assert [r["tag"] for r in rows] == ["billing", "delivery", "account", "product", "other", "TOTAL"]
    assert all(r["total"] == 0 for r in rows)
