import csv
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

TAGS = ["billing", "delivery", "account", "product", "other"]
PRIORITIES = ["low", "medium", "high", "urgent"]


def _parse_week_start(week_start):
    try:
        start = datetime.strptime(week_start, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except ValueError as exc:
        raise ValueError("week_start must be a Monday date in YYYY-MM-DD format") from exc
    if start.weekday() != 0:
        raise ValueError("week_start must be a Monday date in YYYY-MM-DD format")
    end = start + timedelta(days=7)
    return start, end


def _parse_created(created):
    if created.endswith("Z"):
        created = created[:-1] + "+00:00"
    dt = datetime.fromisoformat(created)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def build_report(tickets, week_start):
    start, end = _parse_week_start(week_start)
    counts = {tag: {p: 0 for p in PRIORITIES} for tag in TAGS}
    for ticket in tickets:
        created = _parse_created(ticket["created"])
        if not (start <= created < end):
            continue
        tag = ticket["tag"]
        priority = ticket["priority"]
        if tag in counts and priority in PRIORITIES:
            counts[tag][priority] += 1
    rows = []
    totals = {p: 0 for p in PRIORITIES}
    for tag in TAGS:
        row = {"tag": tag}
        total = 0
        for p in PRIORITIES:
            value = counts[tag][p]
            row[p] = value
            totals[p] += value
            total += value
        row["total"] = total
        rows.append(row)
    total_row = {"tag": "TOTAL"}
    grand = 0
    for p in PRIORITIES:
        total_row[p] = totals[p]
        grand += totals[p]
    total_row["total"] = grand
    rows.append(total_row)
    return rows


def write_csv(rows, path):
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["tag", "low", "medium", "high", "urgent", "total"]
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row[k] for k in fieldnames})


def _tickets_in_week(tickets, week_start):
    start, end = _parse_week_start(week_start)
    result = []
    for ticket in tickets:
        created = _parse_created(ticket["created"])
        if start <= created < end:
            result.append(ticket)
    return result


def main(argv=None):
    import sys

    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        print("Usage: report.py <tickets.json> <WEEK_START>", file=sys.stderr)
        raise SystemExit(1)
    tickets_path, week_start = args
    try:
        tickets = json.loads(Path(tickets_path).read_text())
        rows = build_report(tickets, week_start)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)
    out_path = Path("output") / f"report-{week_start}.csv"
    write_csv(rows, out_path)
    fieldnames = ["tag", "low", "medium", "high", "urgent", "total"]
    print(",".join(fieldnames))
    for row in rows:
        print(",".join(str(row[k]) for k in fieldnames))
    week_tickets = _tickets_in_week(tickets, week_start)
    urgent_ids = [t["id"] for t in week_tickets if t.get("priority") == "urgent"]
    print("Urgent ticket IDs:")
    for tid in urgent_ids:
        print(tid)
    needs_review_count = sum(1 for t in week_tickets if t.get("needs_review") is True)
    print(f"Needs review: {needs_review_count}")


if __name__ == "__main__":
    main()
