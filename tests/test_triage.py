"""The tests that came with the client's code. They all pass... and yet the tool is broken (Lab 3.3)."""

import json
from pathlib import Path

import pytest

from triage import parse_reply

ROOT = Path(__file__).resolve().parent.parent


def test_clean_reply():
    assert parse_reply('{"tag": "delivery", "priority": "high"}') == {
        "tag": "delivery", "priority": "high", "needs_review": False}


@pytest.mark.parametrize("priority", ["low", "medium", "high", "urgent"])
def test_every_priority(priority):
    assert parse_reply(f'{{"tag": "account", "priority": "{priority}"}}')["priority"] == priority


def test_t1003_real_reply_parses():
    replies = json.loads((ROOT / "data" / "model_replies.json").read_text())
    assert parse_reply(replies["T-1003"]) == {
        "tag": "account", "priority": "high", "needs_review": False}


def test_t1012_mixed_case_priority():
    replies = json.loads((ROOT / "data" / "model_replies.json").read_text())
    assert parse_reply(replies["T-1012"]) == {
        "tag": "billing", "priority": "urgent", "needs_review": False}


def test_t1007_unknown_tag_needs_review():
    replies = json.loads((ROOT / "data" / "model_replies.json").read_text())
    assert parse_reply(replies["T-1007"]) == {
        "tag": "other", "priority": "high", "needs_review": True}
