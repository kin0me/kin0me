"""The visitor honeypot: visitors knock on a port by opening an issue, the log shows up in the profile."""
import json

from icons import icon
from kit import DATA, Svg, n

PORTS = {  # the only accepted values: "probe: <key>" as the issue title
    "ssh": ("22", "ssh", "Three wrong passwords and a very confident username. Banned for 7 days, in both directions."),
    "mysql": ("3306", "mysql", "SELECT * FROM secrets; returned 0 rows. The secrets are not in the database."),
    "k8s": ("6443", "kubernetes", "Anonymous is not allowed to list pods. Anonymous has been evicted."),
    "prompt": ("ai", "prompt injection", "Your instructions were read, logged as evidence, and not followed."),
}


def load():
    return json.loads((DATA / "honeypot.json").read_text("utf-8"))


def honeypot(compact):
    log = load()
    size, lead = (16, 30) if compact else (19, 32)
    m = 20 if compact else 32
    W, H = 420 if compact else 840, m + 40 + lead * (max(4, len(log["last"])) + 1) + m
    s = Svg(W, H, f"Honeypot log: {log['total']} knocks so far",
            "Last visitors: " + (", ".join(f"@{v['user']} on {PORTS[v['port']][1]}" for v in log["last"]) or "nobody yet") + ".")
    cw = size * .5
    s.css.append("@keyframes blink{50%{opacity:0}}.blink{animation:blink 1.1s steps(1) infinite}"
                 "@keyframes ping{0%{transform:scale(.4);opacity:1}80%,to{transform:scale(2.2);opacity:0}}.ping{animation:ping 2.2s ease-out infinite}")
    s.add(f'<rect class="deep" width="{W}" height="{H}"/><g transform="translate({m + 6} {m + 16})"><circle class="shu" r="5"/>'
          '<circle class="s-shu ping motion" r="9" stroke-width="2"/></g>',
          s.text(m + 30, m + 22, "honeypot.log", size, "m", "ink"),
          s.text(W - m, m + 22, f"{log['total']} caught", size, "m", "mute", "end"),
          f'<path class="s-line" stroke-width="1.500" d="M{m} {m + 40}H{W - m}"/>')
    y = m + 40 + lead
    cols = (0, 11, 0) if compact else (0, 14, 52)
    rows = log["last"][:6]
    if not rows:
        doors = list(PORTS.values())
        for i, (port, label, _) in enumerate(doors):
            s.add(s.text(m, y, port, size, "m", "go"), s.text(m + 7 * cw, y, label, size, "m", "ink"),
                  s.text(W - m, y, "listening", size, "m", "mute", "end"))
            y += lead
    for i, v in enumerate(rows):
        port, label, _ = PORTS[v["port"]]
        user = "@" + v["user"]
        cap = 20 if compact else 36
        user = user if len(user) <= cap else user[:cap - 1] + "…"
        s.css.append(f"@keyframes in{i}{{from{{opacity:0;transform:translateX(-12px)}}}}.in{i}{{animation:in{i} .4s ease-out {n(.3 + i * .25)}s both}}")
        s.add(f'<g class="in{i}">', s.text(m, y, v["day"][5:], size, "m", "mute") if not compact else "",
              s.text(m + (0 if compact else 8 * cw), y, user, size, "m", "ink"),
              "" if compact else s.text(m + 48 * cw, y, label, size, "m", "go"),
              s.text(W - m, y, "blocked " + port if compact else "blocked", size, "m", "shu", "end"), "</g>")
        y += lead
    s.add(s.text(m, y + 4, "waiting for the next one", size, "m", "mute") if len(rows) < 6 else "",
          f'<rect class="go blink" x="{n(m + 25 * cw)}" y="{n(y + 4 - size * .85)}" width="{n(cw)}" height="{n(size * 1.05)}"/>' if len(rows) < 6 else "")
    return s


def button(label, ic, tone="go"):
    """A small link button. LinkedIn gets its own hand-drawn mark."""
    size = 19
    probe = Svg(10, 10, label, label)
    w = round(probe.width(label, size, "h")) + 66
    s = Svg(w, 48, label, label, panel=False)
    s.add(f'<rect class="up" x="1" y="1" width="{w - 2}" height="46" rx="10"/>'
          f'<rect class="s-{tone}" x="1" y="1" width="{w - 2}" height="46" rx="10" stroke-width="2"/>')
    if ic == "in":
        s.add(f'<rect class="{tone}" x="14" y="13" width="22" height="22" rx="4"/><path class="s-bg" stroke-width="2.600" d="M19.700 22v9M24.700 22v9M24.700 26.500c0-5 6.200-5 6.200 0V31"/>'
              '<circle class="bg" cx="19.700" cy="18.300" r="1.700"/>')
    else:
        s.add(icon(ic, 25, 24, 23, tone, 2))
    s.add(s.text(48, 31, label, size, "h"))
    return s
