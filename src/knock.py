"""Turns open "probe: <port>" issues into honeypot entries.

usage: knock.py issues.json replies/
issues.json comes from: gh issue list --json number,title,author,createdAt

Issues are written by strangers, so nothing is copied from them except a login that
matches GitHub's own format. Titles must equal one of four known values. Bodies are never read.
"""
import json
import re
import sys
from pathlib import Path

from honeypot import PORTS, load
from kit import DATA

TITLES = {f"probe: {key}": key for key in PORTS}
LOGIN = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})")
KEEP = 6


def harvest(issues, log):
    """Returns the new log and {issue number: reply}."""
    last, total, replies = list(log["last"]), log["total"], {}
    for issue in sorted(issues, key=lambda i: int(i["number"])):
        port = TITLES.get(str(issue.get("title", "")).strip())
        user = str((issue.get("author") or {}).get("login", ""))
        day = str(issue.get("createdAt", ""))[:10]
        if not port or not LOGIN.fullmatch(user) or not re.fullmatch(r"\d{4}-\d\d-\d\d", day):
            continue
        total += 1
        last = [{"user": user, "port": port, "day": day}] + [v for v in last if v["user"] != user]
        replies[int(issue["number"])] = (f"**Connection to {PORTS[port][1]} blocked.** {PORTS[port][2]}\n\n"
                                         f"You are intruder number {total}, and your name is now on "
                                         "[my profile](https://github.com/kin0me). Thanks for knocking.\n")
    return {"total": total, "last": last[:KEEP]}, replies


if __name__ == "__main__":
    log, replies = harvest(json.loads(Path(sys.argv[1]).read_text("utf-8")), load())
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for number, body in replies.items():
        (out / f"{number}.md").write_text(body, "utf-8")
    if replies:
        (DATA / "honeypot.json").write_text(json.dumps(log, indent=1) + "\n", "utf-8")
    print(f"{len(replies)} new knocks")
