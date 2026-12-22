"""Ticket triage: turn the AI model's reply for each ticket into a tag and a priority.

The model's replies are recorded in data/model_replies.json, so this lab needs no API key.
In a real job, the same replies would come from an LLM API.

Run: uv run triage.py      -> writes output/tagged.json
"""

import json
import re
from pathlib import Path

TAGS = ["billing", "delivery", "account", "product", "other"]
PRIORITIES = ["low", "medium", "high", "urgent"]


def parse_reply(text: str) -> dict:
    """Read one model reply and return {"tag": ..., "priority": ..., "needs_review": ...}."""
    text = text.strip()
    fence = re.match(r"^```(?:json)?\s*(.*?)\s*```$", text, re.DOTALL)
    if fence:
        text = fence.group(1)
    data = json.loads(text)
    tag = str(data.get("tag", "")).strip().lower()
    if tag not in TAGS:
        tag, needs_review = "other", True
    else:
        needs_review = False
    priority = str(data.get("priority", "low")).strip().lower()
    if priority not in PRIORITIES:
        priority = "low"
    return {"tag": tag, "priority": priority, "needs_review": needs_review}


def triage_all(tickets_path="data/tickets.json", replies_path="data/model_replies.json") -> list[dict]:
    """Return every ticket with its tag, priority and needs_review added."""
    tickets = json.loads(Path(tickets_path).read_text())
    replies = json.loads(Path(replies_path).read_text())
    return [{**ticket, **parse_reply(replies[ticket["id"]])} for ticket in tickets]


def main():
    tagged = triage_all()
    Path("output").mkdir(exist_ok=True)
    Path("output/tagged.json").write_text(json.dumps(tagged, indent=2))
    print(f"Tagged {len(tagged)} tickets -> output/tagged.json")


if __name__ == "__main__":
    main()
