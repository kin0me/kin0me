"""Reads the public contribution calendar and stores {day: count}. No token needed."""
import json
import re
import urllib.request

from kit import DATA

USER = "kin0me"


def parse(html):
    day_of = {cell: day for day, cell in re.findall(r'data-date="(\d{4}-\d\d-\d\d)" id="([\w-]+)"', html)}
    days = {}
    for cell, tip in re.findall(r'<tool-tip[^>]*\bfor="([\w-]+)"[^>]*>([^<]+)<', html):
        if cell in day_of:
            m = re.match(r"([\d,]+) contribution", tip.strip())
            days[day_of[cell]] = int(m[1].replace(",", "")) if m else 0
    if len(days) < 300:  # layout changed: keep yesterday's data and make the run fail loudly
        raise SystemExit(f"calendar not understood, only {len(days)} days found")
    return dict(sorted(days.items()))


if __name__ == "__main__":
    req = urllib.request.Request(f"https://github.com/users/{USER}/contributions", headers={"User-Agent": "profile-garden"})
    with urllib.request.urlopen(req, timeout=30) as r:
        days = parse(r.read().decode("utf-8"))
    (DATA / "contributions.json").write_text(json.dumps(days, indent=0) + "\n", "utf-8")
    print(f"{sum(days.values())} contributions over {len(days)} days")
