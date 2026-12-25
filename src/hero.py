"""The night watch: a sansho bud opens into an eye and its light sweeps the field."""
import math
import random

from kit import Svg, n

SWEEP = 14.0


def hero(compact):
    W, H = (420, 600) if compact else (840, 460)
    s = Svg(W, H, "Kinomé. I build and defend systems. AI helps me, and never takes a break.",
            "Servers rise in a field at night. A sansho bud opens into an eye. Its beam sweeps a field at night and drops hostile packets while normal traffic passes.")
    ex, ey = (212, 168) if compact else (640, 196)
    ground = H - 62
    rnd = random.Random(7)

    # sky
    s.defs.append('<linearGradient id="sky" x2="0" y2="1"><stop style="stop-color:var(--deep)"/>'
                  '<stop offset="1" style="stop-color:var(--up)"/></linearGradient>'
                  '<linearGradient id="ray" x2="0" y2="1"><stop style="stop-color:var(--ray);stop-opacity:var(--beam)"/>'
                  '<stop offset="1" style="stop-color:var(--ray);stop-opacity:.06"/></linearGradient>'
                  '<radialGradient id="pool"><stop style="stop-color:var(--leaf);stop-opacity:.95"/>'
                  '<stop offset="1" style="stop-color:var(--leaf);stop-opacity:0"/></radialGradient>'
                  f'<clipPath id="air"><rect width="{W}" height="{ground + 6}"/></clipPath>')
    s.add(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    s.css.append(".star{fill:var(--ink);opacity:var(--star)}@keyframes tw{50%{opacity:.15}}.tw{animation:tw 4s ease-in-out infinite}")
    for i in range(26 if compact else 48):
        x, y = rnd.uniform(8, W - 8), rnd.uniform(8, ground - 110)
        tw = f' style="animation-delay:-{n(rnd.uniform(0, 4))}s"' if i % 4 == 0 else ""
        s.add(f'<circle class="star{" tw" if tw else ""}"{tw} cx="{n(x)}" cy="{n(y)}" r="{n(rnd.uniform(.5, 1.3))}"/>')

    # hills
    s.add(f'<path class="hill" d="M0 {ground - 34}C{W * .18:.0f} {ground - 74} {W * .3:.0f} {ground - 52} {W * .46:.0f} {ground - 40}'
          f'S{W * .8:.0f} {ground - 92} {W} {ground - 46}V{H}H0Z"/>')

    # beam: angle sampled on a sine so the hits below land exactly on time
    depth = ground - ey
    a0 = math.degrees(math.atan((ex - (30 if compact else 70)) / depth))
    a1 = math.degrees(math.atan((ex - (W - 30)) / depth))
    mid, amp = (a0 + a1) / 2, (a0 - a1) / 2

    def angle(t):
        return mid + amp * math.cos(2 * math.pi * t / SWEEP)

    steps = [i * SWEEP / 56 for i in range(57)]
    s.frames("sweep", [(t, f"transform:rotate({angle(t):.2f}deg)") for t in steps], SWEEP, delay=2)
    s.frames("spot", [(t, f"transform:translateX({ex - depth * math.tan(math.radians(angle(t))):.1f}px) "
                          f"scaleX({1 / math.cos(math.radians(angle(t))) ** 1.4:.2f})") for t in steps], SWEEP, delay=2)
    s.frames("look", [(t, f"transform:translate({-math.sin(math.radians(angle(t))) * 17:.1f}px,"
                          f"{math.cos(math.radians(angle(t))) * 9:.1f}px)") for t in steps], SWEEP, delay=2)
    reach, half = 900, math.tan(math.radians(6.5)) * 900
    s.add(f'<g clip-path="url(#air)" class="lit"><g transform="translate({ex} {ey})"><g class="sweep">'
          f'<path fill="url(#ray)" d="M-10 0L-{half:.0f} {reach}H{half:.0f}L10 0Z"/></g></g></g>')

    # racks, built unit by unit
    s.css.append("@keyframes build{from{opacity:0;transform:translateY(-26px)}}@keyframes led{50%{opacity:.2}}.led{animation:led 1.6s steps(1) infinite}")
    racks = [(12, 2), (52, 3), (W - 50, 3)] if compact else [(34, 3), (76, 5), (500, 3), (542, 5), (584, 4)]
    for i, (rx, units) in enumerate(racks):
        for u in range(units):
            top = ground + 2 - (u + 1) * 15
            s.add(f'<g style="animation:build .45s cubic-bezier(.3,1.3,.5,1) {n(.2 + i * .16 + u * .22)}s both">'
                  f'<rect class="line" x="{rx}" y="{top}" width="36" height="13" rx="2.500"/><path class="s-hill" stroke-width="2.500" d="M{rx + 17} {top + 6.5}h13"/>'
                  f'<circle class="{"gold" if (i + u) % 4 == 0 else "leaf"} led" style="animation-delay:-{n((i * 7 + u * 5) % 16 / 10)}s" cx="{rx + 7}" cy="{top + 6.5}" r="2.200"/></g>')

    # field with the pool of light
    s.add(f'<path class="field" d="M0 {ground}Q{W / 2:.0f} {ground - 10} {W} {ground + 2}V{H}H0Z"/>'
          f'<g transform="translate(0 {ground + 16})"><g class="lit"><g class="spot" style="transform:translateX({ex}px)">'
          f'<ellipse rx="66" ry="17" fill="url(#pool)"/></g></g></g>')

    # traffic
    def hit_time(x, second):
        a = math.degrees(math.atan((ex - x) / depth))
        t = math.acos(max(-1, min(1, (a - mid) / amp))) * SWEEP / (2 * math.pi)
        return SWEEP - t if second else t

    lane = ground + 13
    foes = ([(110, 0, "tcp/22"), (300, 0, "tcp/3306"), (190, 1, "tcp/445")] if compact else
            [(170, 0, "tcp/22"), (430, 0, "tcp/3306"), (700, 0, "tcp/445"), (300, 1, "tcp/6443")])
    s.css.append("@keyframes lit{from{opacity:0}}.lit{animation:lit .9s ease-out 1.9s both}")
    for i, (x, second, port) in enumerate(foes):
        t = hit_time(x, second)
        born = max(.01, t - 3)
        s.frames(f"foe{i}", [(0, "opacity:0;transform:translateX(-54px)"), (born, "opacity:0;transform:translateX(-54px)"),
                             (born + .4, "opacity:1"), (t, "opacity:1;transform:none"),
                             (t + .15, "opacity:0;transform:none"), (SWEEP, "opacity:0;transform:none")], SWEEP, delay=2)
        s.frames(f"pop{i}", [(0, "opacity:0;transform:scale(.2)"), (t, "opacity:0;transform:scale(.2)"),
                             (t + .1, "opacity:1;transform:scale(.6)"), (t + .8, "opacity:0;transform:scale(2.6)"),
                             (SWEEP, "opacity:0;transform:scale(2.6)")], SWEEP, delay=2)
        s.frames(f"tag{i}", [(0, "opacity:0;transform:translateY(8px)"), (t, "opacity:0;transform:translateY(8px)"),
                             (t + .25, "opacity:1;transform:none"), (t + 1.9, "opacity:1;transform:translateY(-6px)"),
                             (t + 2.4, "opacity:0;transform:translateY(-10px)"), (SWEEP, "opacity:0")], SWEEP, delay=2)
        s.add(f'<g class="motion" transform="translate({x} {lane})"><g class="foe{i}"><rect class="shu" x="-6" y="-6" width="12" height="12" rx="2"/>'
              f'<path class="s-shu" stroke-width="2" stroke-dasharray="7 4" d="M-10 0h-26" opacity=".7"/></g>'
              f'<circle class="s-shu pop{i}" r="13" stroke-width="2.5"/><g class="tag{i}">'
              + s.text(0, -26, f"DROP {port}", 16, "m", "shu", "middle") + "</g></g>")
    for i in range(3 if compact else 5):
        dur = 9 + i * 1.7
        s.frames(f"ok{i}", [(0, "transform:translateX(-20px)"), (dur, f"transform:translateX({W + 20}px)")], dur, delay=-i * 3.1)
        s.add(f'<g class="motion"><g class="ok{i}"><rect class="ink" y="{lane + 14 + i % 3 * 8}" width="7" height="7" rx="1.5" opacity=".85"/></g></g>')

    # branch
    root = (W + 14, ey + (64 if compact else 46))
    c1 = (ex + (root[0] - ex) * .62, ey + (70 if compact else 62))
    bud = 74 if compact else 84
    j = (ex + bud - 8, ey + 3)

    def on(t):
        return tuple((1 - t) ** 2 * j[k] + 2 * t * (1 - t) * c1[k] + t * t * root[k] for k in (0, 1))

    s.css.append("@keyframes sway{0%,to{transform:rotate(-2.2deg)}50%{transform:rotate(2.6deg)}}"
                 "@keyframes sprout{from{transform:scale(0) rotate(-40deg)}70%{transform:scale(1.07) rotate(3deg)}to{transform:none}}"
                 ".sway{animation:sway 6s ease-in-out infinite}.sprout{animation:sprout 1.3s cubic-bezier(.2,.8,.3,1) both}")

    def grow(x, y, rot, leaflets, length, delay, cls="leaf", bend=.12):
        s.add(f'<g transform="translate({n(x)} {n(y)}) rotate({n(rot)})"><g class="sprout" style="animation-delay:{n(delay)}s">'
              f'<g class="sway" style="animation-delay:-{n(rnd.uniform(0, 6))}s">{s.leaf(leaflets, length, cls, bend)}</g></g></g>')

    s.add(f'<path class="s-stem" stroke-width="9" stroke-linecap="round" d="M{n(root[0])} {n(root[1])}Q{n(c1[0])} {n(c1[1])} {n(j[0])} {n(j[1])}"/>')
    for t, up, lf, ln in ([(.45, -1, 7, 74), (.8, 1, 7, 70)] if compact else [(.34, -1, 7, 80), (.6, 1, 9, 92), (.82, -1, 11, 112)]):
        x, y = on(t)
        s.add(s.thorns(x, y, 14, 15))
        grow(x, y, -66 if up < 0 else 74, lf, ln, .5 + (1 - t))

    # leaves around the bud, like lashes
    lashes = [(-162, 7, 78), (-133, 9, 98), (-105, 11, 112), (-77, 11, 112), (-49, 9, 96)]
    k = .84 if compact else 1
    for i, (a, lf, ln) in enumerate(lashes):
        r = math.radians(a)
        grow(ex + math.cos(r) * bud * .62, ey + math.sin(r) * bud * .46, a, lf, ln * k, .9 + i * .13, "leaf" if i % 2 else "stem")
    for a, lf, ln in ((152, 5, 56), (118, 5, 60), (64, 5, 60)):
        r = math.radians(a)
        grow(ex + math.cos(r) * bud * .62, ey + math.sin(r) * bud * .46, a, lf, ln * k, 1.5, "stem", -.1)

    # the bud, with the eye inside
    q = bud / 84
    s.frames("lid", [(0, "transform:scaleY(1)"), (4.1, "transform:scaleY(1)"), (4.2, "transform:scaleY(.04)"), (4.34, "transform:scaleY(1)"),
                     (9.6, "transform:scaleY(1)"), (9.7, "transform:scaleY(.04)"), (9.84, "transform:scaleY(1)"), (10.1, "transform:scaleY(1)"),
                     (10.2, "transform:scaleY(.04)"), (10.34, "transform:scaleY(1)"), (SWEEP, "transform:scaleY(1)")], SWEEP, delay=2.4)
    s.css.append("@keyframes wake{from{transform:scaleY(.03)}to{transform:none}}.wake{animation:wake 1.1s cubic-bezier(.3,.9,.3,1) 1.3s both}"
                 "@keyframes turn{to{transform:rotate(360deg)}}.turn{animation:turn 24s linear infinite}")
    s.defs.append('<clipPath id="slit"><path class="wake" d="M-60 0C-30-46 30-46 60 0C30 44-30 44-60 0Z"/></clipPath>')
    ticks = "".join(f'<path d="M0 -16V-25" transform="rotate({i * 20})"/>' for i in range(18))
    s.add(f'<g transform="translate({ex} {ey}) rotate(3) scale({n(q)})">'
          '<path class="stem" d="M-88 0C-52-66 40-72 90 2C44 68-50 64-88 0Z"/>'
          '<path class="leaf" d="M-88 0C-52-66 40-72 90 2C40-46-46-44-88 0Z"/>'
          '<path class="s-bg" stroke-width="2" opacity=".4" d="M-72 12C-30 58 34 56 70 16M-40-39C-10-55 22-54 48-37"/>'
          '<g class="lid"><g clip-path="url(#slit)"><rect class="eye" x="-64" y="-50" width="128" height="100"/>'
          f'<g class="look"><circle class="iris" r="29"/><g class="turn ticks">{ticks}</g>'
          '<circle class="pupil" r="13.5"/><circle cx="-6" cy="-7" r="4.6" fill="#fff"/></g></g></g></g>')
    s.css.append(".eye{fill:#f8f4e1}.iris{fill:#ffc94d}.pupil{fill:#101b36}.ticks{stroke:#a86a00;stroke-width:2.6;fill:none}")

    # name
    if compact:
        s.add(s.text(W / 2, 352, "Kinomé", 84, "d", "ink", "middle"),
              s.text(W / 2, 400, "I build and defend systems.", 25, "h", "ink", "middle"),
              s.text(W / 2, 430, "AI helps me, and never takes a break.", 20, "h", "go", "middle"),
              s.text(W / 2, 462, "open source at heart", 16, "m", "mute", "middle"))
    else:
        s.add(s.text(42, 168, "Kinomé", 96, "d"),
              s.text(46, 226, "I build and defend systems.", 28, "h"),
              s.text(46, 262, "AI helps me, and never takes a break.", 25, "h", "go"),
              s.text(46, 300, "open source at heart", 18, "m", "mute"))
        s.add('<g transform="translate(786 26)"><rect class="s-go" width="32" height="98" rx="4" stroke-width="2"/>'
              + "".join(s.text(16, 29 + i * 29, c, 23, "d", "go", "middle") for i, c in enumerate("木の芽")) + "</g>")

    # grass in front
    blades = "".join(f"M{x} {H}q{n(rnd.uniform(-2, 2))} -{n(h * .6)} {n(rnd.uniform(-6, 6))} -{n(h)}"
                     for x in range(4, W, 9) for h in [rnd.uniform(8, 24)])
    s.add(f'<path class="s-stem" stroke-width="2" stroke-linecap="round" opacity=".55" d="{blades}"/>')
    return s
