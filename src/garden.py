"""The quieter scenes: the name, the year, the languages and the quotes."""
import json
import math
import random
from datetime import date, timedelta

from kit import DATA, Svg, n

SWAY = ("@keyframes sway{0%,to{transform:rotate(-2deg)}50%{transform:rotate(2.5deg)}}.sway{animation:sway 6s ease-in-out infinite}"
        "@keyframes sprout{from{transform:scale(0)}70%{transform:scale(1.06)}to{transform:none}}"
        ".sprout{animation:sprout .9s cubic-bezier(.2,.8,.3,1) both}")


def name(compact):
    W, H = (420, 290) if compact else (840, 330)
    s = Svg(W, H, "木の芽, kinome: tree, of, bud",
            "The three characters of kinome: tree, of, bud. The last one alternates with the character for eye, which is also read me.")
    T = 9.0
    xs, y, size = ((78, 210, 342), 164, 124) if compact else ((172, 420, 668), 208, 172)
    s.frames("bud", [(0, "opacity:1;transform:none"), (4, "opacity:1;transform:none"), (4.5, "opacity:0;transform:scale(1.1,.05)"),
                     (8.3, "opacity:0;transform:scale(1.1,.05)"), (8.8, "opacity:1;transform:none"), (T, "opacity:1;transform:none")], T, "ease-in-out")
    s.frames("eye", [(0, "opacity:0;transform:scale(1.1,.05)"), (4.4, "opacity:0;transform:scale(1.1,.05)"), (4.9, "opacity:1;transform:none"),
                     (7.9, "opacity:1;transform:none"), (8.4, "opacity:0;transform:scale(1.1,.05)"), (T, "opacity:0;transform:scale(1.1,.05)")], T, "ease-in-out")
    s.css.append(".eye{opacity:0}" + SWAY)
    a, b = (22, 17) if compact else (28, 20)
    for x, c, read, mean in zip(xs, "木の", ("ki", "no"), ("tree", "of")):
        s.add(s.text(x, y, c, size, "b", "ink", "middle"), s.text(x, y + 62, mean, a, "d", "ink", "middle"),
              s.text(x, y + 62 + b * 1.5, read, b, "m", "mute", "middle"))
    x = xs[2]
    mid = y - size * .36
    for cls, c, mean in (("bud", "芽", "bud"), ("eye", "目", "eye")):
        s.add(f'<g transform="translate({x} {n(mid)})"><g class="{cls}">' + s.text(0, size * .36, c, size, "b", "go", "middle") + "</g></g>")
        s.add(f'<g transform="translate({x} {y + 55})"><g class="{cls}">' + s.text(0, 7, mean, a, "d", "go", "middle") + "</g></g>")
    s.add(s.text(x, y + 62 + b * 1.5, "me", b, "m", "mute", "middle"))
    # a young shoot leaning in from the corner
    for tx, ty, rot, lf, ln in ([(424, 6, 150, 9, 90), (424, 2, 118, 7, 78)] if compact else [(846, 4, 150, 11, 120), (846, 0, 116, 9, 104), (-6, 334, -32, 11, 118), (-6, 336, -66, 9, 100)]):
        s.add(f'<g transform="translate({tx} {ty}) rotate({rot})"><g class="sway">{s.leaf(lf, ln, "stem")}</g></g>')
    return s


def year(compact):
    days = {date.fromisoformat(k): v for k, v in json.loads((DATA / "contributions.json").read_text("utf-8")).items()}
    last = max(days)
    first = min(days)
    start = first - timedelta(days=(first.weekday() + 1) % 7)
    weeks = [0] * ((last - start).days // 7 + 1)
    for d, c in days.items():
        weeks[(d - start).days // 7] += c
    total = sum(weeks)
    offset = 0
    if compact:
        offset = max(0, len(weeks) - 26)
        weeks = weeks[offset:]
        total = sum(weeks)
    W, H = (420, 316) if compact else (840, 316)
    s = Svg(W, H, f"{total} contributions {'in the last six months' if compact else 'in the last year'}, drawn as a branch",
            "One leaf per active week, one leaflet per contribution. Quiet weeks stay dormant as small buds. Redrawn every day.")
    s.css.append(SWAY)
    x0, x1, base = (24, 372, 130) if compact else (30, 780, 128)

    def at(i):
        t = i / max(1, len(weeks) - 1)
        x = x0 + (x1 - x0) * t
        k = 1.7 if compact else 1
        u = (x - x0) / (x1 - x0)
        return x, base + 14 * (1 - u) + 9 * math.sin(u * 6.5 / k)

    pts = [at(i) for i in range(len(weeks))]
    s.add(f'<path class="s-stem" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" d="M-6 {n(pts[0][1] + 2)}L'
          + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + '"/>')
    side, seen = -1, None
    for i, (x, y) in enumerate(pts):
        d = start + timedelta(days=7 * (i + offset) + 6)
        if d.month != seen:
            if seen is not None and x < x1 - 8 and x > x0 + 6:
                s.add(s.text(x, H - 50, d.strftime("%b"), 15, "m", "mute", "middle"))
            seen = d.month
        c = weeks[i]
        if not c:
            s.add(f'<circle class="stem" cx="{n(x)}" cy="{n(y + (4 if i % 2 else -4))}" r="3"/>')
            continue
        leaflets = min(c, 31)
        length = min(108, 26 + leaflets * 5.2)
        side = -side
        rot = -78 + (i % 3) * 9 if side > 0 else 62 + (i % 3) * 9
        newest = i == len(weeks) - 1
        s.add(s.thorns(x, y, 0, 8) if c > 4 else "",
              f'<g transform="translate({n(x)} {n(y)}) rotate({rot})"><g class="sprout" style="animation-delay:{n(i * (1.6 / len(weeks)))}s">'
              f'<g class="sway" style="animation-delay:-{n(i * .7 % 6)}s">{s.leaf(leaflets, length, "leaf" if side > 0 or newest else "stem", .08, 20)}</g></g></g>')
    # the bud of today
    x, y = pts[-1]
    s.css.append("@keyframes beat{0%,to{transform:scale(1)}50%{transform:scale(1.14)}}.beat{animation:beat 2.4s ease-in-out infinite}")
    s.add(f'<g transform="translate({n(x)} {n(y)}) rotate(-12)"><g class="beat"><path class="leaf" d="M-2 0C6-15 22-14 34 0C22 13 6 13-2 0Z"/>'
          '<ellipse cx="16" cy="-.500" rx="9" ry="5" fill="#f8f4e1"/><circle cx="16.500" cy="-.500" r="3.200" fill="#101b36"/></g></g>')
    txt = f"{total} contributions, {'last six months' if compact else 'last twelve months'}"
    s.add(s.text(24 if compact else 30, H - 18, txt, 17 if compact else 18, "h", "ink"))
    if not compact:
        s.add(s.text(W - 30, H - 18, "one leaf a week, one leaflet a contribution", 17, "t", "mute", "end"))
    return s


def languages(compact):
    langs = json.loads((DATA / "languages.json").read_text("utf-8"))
    W, H = (420, 560) if compact else (840, 300)
    s = Svg(W, H, "Languages: " + ", ".join(f"{x['name']} ({x['level']})" for x in langs),
            "Four plants, one per language. The better I speak it, the further it has grown.")
    s.css.append(SWAY + "@keyframes push{0%{transform:scale(.55)}70%,90%{transform:scale(1)}to{transform:scale(.55)}}.push{animation:push 7s ease-in-out infinite}")
    cols = 2 if compact else 4
    cw = W / cols
    for i, lang in enumerate(langs):
        x = cw * (i % cols + .5)
        g = (204 if compact else 206) + (i // cols) * 256
        st = lang["stage"]
        h = (34, 66, 98, 128)[st - 1]
        plant = [f'<path class="s-stem" stroke-width="4.500" stroke-linecap="round" d="M0 0Q-5 {-h / 2:.0f} 0 {-h}"/>']
        for k in range(st - 1):
            yy = -h * (k + 1) / (st + .1)
            lf, ln = (9, 62) if st > 2 else (7, 50)
            plant.append(s.thorns(-2, yy, 90, 9))
            for sd, rot in ((1, -34), (-1, -146)):
                plant.append(f'<g transform="translate(-2 {n(yy)}) rotate({rot})"><g class="sway" style="animation-delay:-{k * 1.3 + i + (sd > 0) * 2:.1f}s">'
                             f'{s.leaf(lf, ln, "leaf" if sd > 0 else "stem", .1 * sd)}</g></g>')
        if st == 4:
            plant.append(f'<g transform="translate(0 {-h}) rotate(-90)"><g class="sway">{s.leaf(9, 56, "leaf", 0)}</g></g>')
        else:
            for rot in (-62, -118):
                plant.append(f'<g transform="translate(0 {-h}) rotate({rot})">{s.leaf(3, 22 + st * 4, "stem", 0)}</g>')
            plant.append(f'<path class="leaf" transform="translate(0 {-h + 2})" d="M0 0C-11-8-9-20 0-28C9-20 11-8 0 0Z"/>')
        s.add(f'<g transform="translate({n(x)} {g})"><g class="{"push" if st == 1 else ""}">{"".join(plant)}</g></g>',
              f'<path class="s-line" stroke-width="3" stroke-linecap="round" d="M{n(x - 62)} {g}h124"/>',
              s.text(x, g + 32, lang["hello"], 22, "d", "ink", "middle"),
              s.text(x, g + 57, lang["name"], 17, "h", "go", "middle"),
              s.text(x, g + 79, lang["level"], 16, "t", "mute", "middle"))
    return s


def quotes(compact, today=None):
    deck = json.loads((DATA / "quotes.json").read_text("utf-8"))
    random.Random((today or date.today()).toordinal()).shuffle(deck)
    W, H = (420, 230) if compact else (840, 190)
    s = Svg(W, H, "Quotes, reshuffled every day", " ".join(f"{q} ({a})." for q, a in deck))
    each = 6.5
    T = each * len(deck)
    size, lead, m = (25, 34, 26) if compact else (31, 42, 48)
    for i, (q, a) in enumerate(deck):
        t0 = i * each
        lines = s.balance(q, size, "h", W - 2 * m)
        y = (H - 46 - len(lines) * lead) / 2 + size
        off, on = "opacity:0;transform:translateY(14px)", "opacity:1;transform:none"
        out = "opacity:0;transform:translateY(-14px)"
        s.frames(f"q{i}", ([(0, off)] if i else []) + [(t0, off), (t0 + .6, on), (t0 + each - .5, on), (t0 + each - .02, out), (T, out)], T, "ease-out")
        if i:
            s.css.append(f"g.q{i}{{opacity:0}}")
        s.add(f'<g class="q{i}">' + "".join(s.text(m, y + k * lead, ln, size, "h") for k, ln in enumerate(lines))
              + s.text(m, y + len(lines) * lead + 2, a, 18, "m", "go") + "</g>")
    s.css.append(f"@keyframes bar{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}.bar{{animation:bar {each}s linear infinite}}")
    s.add(f'<g transform="translate(0 {H - 5})"><rect class="leaf bar" width="{W}" height="5"/></g>')
    return s
