"""The tests that came with the client's code. They all pass... and yet the tool is broken (Lab 3.3)."""

import pytest

from triage import parse_reply


def test_clean_reply():
    assert parse_reply('{"tag": "delivery", "priority": "high"}') == {
        "tag": "delivery", "priority": "high", "needs_review": False}


@pytest.mark.parametrize("priority", ["low", "medium", "high", "urgent"])
def test_every_priority(priority):
    assert parse_reply(f'{{"tag": "account", "priority": "{priority}"}}')["priority"] == priority
