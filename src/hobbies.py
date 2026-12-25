"""Off duty: four small scenes that share one tempo, set by the drum."""
import random

from icons import icon
from kit import Svg, n

BEAT = .5  # seconds


def lifter(s):
    s.frames("bar", [(0, "transform:translateY(50px)"), (.4, "transform:translateY(50px)"), (1.2, "transform:none"),
                     (2.2, "transform:none"), (3.4, "transform:translateY(50px)"), (4, "transform:translateY(50px)")], 4, "ease-in-out")
    s.frames("arms", [(0, "transform:scaleY(.074)"), (.4, "transform:scaleY(.074)"), (1.2, "transform:none"),
                      (2.2, "transform:none"), (3.4, "transform:scaleY(.074)"), (4, "transform:scaleY(.074)")], 4, "ease-in-out")
    plates = "".join(f'<rect class="{c}" x="{sx * x - 5}" y="{-134 - h / 2}" width="10" height="{h}" rx="3"/>'
                     for sx in (-1, 1) for x, h, c in ((50, 50, "shu"), (62, 36, "gold")))
    return ('<path class="s-ink" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" d="M-20 -4L-10 -26L0 -46L10 -26L20 -4"/>'
            '<path class="s-leaf" stroke-width="22" stroke-linecap="round" d="M0 -72V-54"/>'
            '<circle class="ink" cy="-99" r="11"/>'
            '<g transform="translate(0 -80)"><g class="arms"><path class="s-ink" stroke-width="8" stroke-linecap="round" vector-effect="non-scaling-stroke" '
            'd="M-10 0L-28 -54M10 0L28 -54"/></g></g>'
            f'<g class="bar"><path class="s-mute" stroke-width="5" stroke-linecap="round" d="M-74 -134H74"/>{plates}</g>')


def drum(s):
    rnd = random.Random(3)
    for side in (0, 1):
        up = -34 if side == 0 else 34
        shift = side * BEAT
        s.css.append(f"@keyframes st{side}{{0%,to{{transform:none}}45%{{transform:rotate({up}deg)}}80%{{transform:rotate({up * .8:.0f}deg)}}}}"
                     f".st{side}{{animation:st{side} {2 * BEAT}s ease-in {n(shift)}s infinite}}"
                     f"@keyframes hit{{0%{{transform:scale(.3);opacity:1}}70%,to{{transform:scale(1.5);opacity:0}}}}"
                     f".hit{side}{{animation:hit {2 * BEAT}s ease-out {n(shift)}s infinite}}")
    paper = ""
    for i in range(16):
        x, d = rnd.uniform(-88, 88), rnd.uniform(3.2, 5.6)
        s.css.append(f".p{i}{{animation:fall {n(d)}s linear -{n(rnd.uniform(0, 5))}s infinite}}")
        paper += (f'<g transform="translate({n(x)} -168)"><rect class="{("shu", "gold", "leaf", "ink")[i % 4]} p{i}" width="6" height="6" rx="1"/></g>')
    s.css.append("@keyframes fall{0%{transform:none;opacity:0}8%,85%{opacity:1}to{transform:translate(12px,164px) rotate(540deg);opacity:0}}")
    lace = "M-46 -70" + "".join(f"L{-46 + (i + 1) * 92 / 8:.1f} {-32 if i % 2 == 0 else -70}" for i in range(8))
    return (f'<g class="motion">{paper}</g>'
            '<path class="s-mute" stroke-width="4" stroke-linecap="round" d="M-26 -26L-36 0M26 -26L36 0M0 -20V0"/>'
            '<path class="shu" d="M-48 -78V-30A48 12 0 0 0 48 -30V-78Z"/>'
            f'<path class="s-ink" stroke-width="2.500" stroke-linejoin="round" d="{lace}"/>'
            '<path class="s-gold" stroke-width="6" d="M-48 -32A48 12 0 0 0 48 -32M-48 -76A48 12 0 0 0 48 -76"/>'
            '<ellipse cy="-78" rx="48" ry="12" fill="#f8f4e1"/><ellipse class="s-gold" cy="-78" rx="48" ry="12" stroke-width="3"/>'
            + "".join(f'<g transform="translate({x} -78)" class="motion"><ellipse class="s-stem hit{i}" rx="20" ry="6" stroke-width="2.500"/></g>'
                      f'<g transform="translate({sx * 66} -118)"><g class="st{i}"><path class="s-ink" stroke-width="5" stroke-linecap="round" d="M0 0L{-sx * 52} 36"/>'
                      f'<circle class="ink" cx="{-sx * 53}" cy="36.500" r="4.500"/><circle class="leaf" r="8"/></g></g>'
                      for i, (x, sx) in enumerate(((-13, -1), (13, 1)))))


def trail(s):
    pts = [(-58, -6), (30, -22), (-26, -46), (24, -68), (-4, -90), (12, -122)]
    T = 10
    leg = 7.4 / (len(pts) - 1)
    stops = [(i * leg, f"opacity:1;transform:translate({x}px,{y}px)") for i, (x, y) in enumerate(pts)]
    s.frames("walk", stops + [(9.2, stops[-1][1]), (9.6, "opacity:0;transform:translate(12px,-122px)"), (9.7, f"opacity:0;transform:translate({pts[0][0]}px,{pts[0][1]}px)"),
                              (T, stops[0][1])], T)
    s.css.append(f"@keyframes step{{50%{{transform:translateY(-3px)}}}}.step{{animation:step {BEAT}s ease-in-out infinite}}")
    line = "M" + "L".join(f"{x} {y}" for x, y in pts)
    return ('<circle fill="#f7bd3c" cx="-52" cy="-128" r="15"/>'
            '<path class="line" d="M-96 0L-48 -86L-14 -34L46 -104L98 0Z"/><path class="stem" d="M-78 0L12 -132L88 0Z"/>'
            '<path fill="#f8f4e1" d="M12 -132L-7 -104L2 -109L10 -99L18 -109L28 -104Z"/>'
            f'<path stroke="#f8f4e1" fill="none" stroke-width="2.500" stroke-dasharray="1 6" stroke-linecap="round" d="{line}"/>'
            # the yellow signpost of Swiss hiking trails
            '<path class="s-mute" stroke-width="4" d="M-82 0V-58"/><path fill="#ffd100" stroke="#101b36" stroke-width="1.500" d="M-92 -58H-58L-49 -50L-58 -42H-92Z"/>'
            '<g class="walk" style="transform:translate(12px,-122px)"><g class="step"><circle class="shu" cy="-13" r="4.500"/>'
            '<path class="s-shu" stroke-width="5" stroke-linecap="round" d="M0 -7V-1"/><rect class="gold" x="-7" y="-9" width="4.500" height="8" rx="1.500"/></g></g>')


def camera(s):
    T = 8 * BEAT
    s.frames("iris", [(0, "transform:none"), (.85, "transform:none"), (1, "transform:scale(.18)"), (1.2, "transform:none"), (T, "transform:none")], T)
    s.frames("flash", [(0, "opacity:0;transform:scale(.3)"), (.95, "opacity:0;transform:scale(.3)"), (1.02, "opacity:1;transform:scale(1)"),
                       (1.4, "opacity:0;transform:scale(1.5)"), (T, "opacity:0")], T)
    s.frames("print", [(0, "opacity:0;transform:translate(-26px,46px) scale(.3)"), (1.2, "opacity:0;transform:translate(-26px,46px) scale(.3)"),
                       (1.8, "opacity:1;transform:none"), (3.5, "opacity:1;transform:none"), (3.9, "opacity:0;transform:translateY(-12px)"), (T, "opacity:0")], T, "ease-out")
    rays = "".join(f'<path d="M0 -10V-24" transform="rotate({a})"/>' for a in range(0, 360, 45))
    blades = "".join(f'<path d="M0 -21L14 -9" transform="rotate({a})"/>' for a in range(0, 360, 60))
    return ('<path class="s-mute" stroke-width="5" stroke-linecap="round" d="M-6 -40L-38 0M6 -40L38 0M0 -40V0"/>'
            '<rect class="ink" x="-26" y="-116" width="40" height="18" rx="5"/><rect class="ink" x="-56" y="-106" width="112" height="68" rx="10"/>'
            '<rect class="leaf" x="-56" y="-88" width="112" height="34"/><circle class="ink" cy="-71" r="31"/><circle class="deep" cy="-71" r="25"/>'
            f'<g transform="translate(0 -71)"><g class="s-line" stroke-width="2">{blades}</g><circle class="gold iris" r="13"/><circle cx="-8" cy="-9" r="3.500" fill="#fff"/></g>'
            f'<g transform="translate(-42 -118)" class="motion"><g class="flash s-gold" stroke-width="4" stroke-linecap="round">{rays}</g></g>'
            '<g transform="translate(62 -132) rotate(9)"><g class="print"><rect x="-23" y="-28" width="46" height="54" rx="3" class="s-line" style="fill:#f8f4e1" stroke-width="1.500"/>'
            f'<rect class="up" x="-18" y="-23" width="36" height="36"/><g transform="translate(-9 9) rotate(-52)">{s.leaf(7, 34)}</g></g></g>')


SCENES = [(lifter, "Sport", "fitness"), (drum, "Music", "percussion"), (trail, "Nature", "hiking"), (camera, "Photography", "amateur")]


def hobbies(compact):
    W, H = (420, 540) if compact else (840, 284)
    s = Svg(W, H, "Off duty: fitness, percussion, hiking, photography",
            "Four small scenes on one tempo: a lifter presses a barbell, two sticks play a drum under carnival confetti, "
            "a hiker climbs past a yellow signpost, a camera takes a picture of a leaf.")
    cols = 2 if compact else 4
    cw = W / cols
    for i, (draw, title, sub) in enumerate(SCENES):
        x, g = cw * (i % cols + .5), 200 + (i // cols) * 262
        s.add(f'<g transform="translate({n(x)} {g})">{draw(s)}</g>',
              f'<path class="s-line" stroke-width="3" stroke-linecap="round" d="M{n(x - 88)} {g}h176"/>',
              s.text(x, g + 34, title, 21, "d", "ink", "middle"), s.text(x, g + 59, sub, 17, "t", "go", "middle"))
    return s


def button(label, ic, tone="go"):
    """A small link button. LinkedIn gets its own hand-drawn mark."""
    size = 19
    w = round(Svg(1, 1, "", "").width(label, size, "h")) + 66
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
