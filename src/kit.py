"""Small SVG toolkit: outlined text, theme tokens, timelines and sansho leaves.

Text is drawn from glyph outlines (glyphs.json), so the images need no web font,
no script and no external request. They look the same everywhere.
"""
import json
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data"
GLYPHS = json.loads((ROOT / "src" / "glyphs.json").read_text("utf-8"))

# Fonts: d = Dela Gothic One, b = Yuji Syuku, t/h = M PLUS 1 (500/800), m = M PLUS 1 Code
NIGHT = dict(bg="#101b36", deep="#0a1228", up="#1a294f", line="#34477a", ink="#f3f0de", mute="#a3b1d1",
             leaf="#a9d15a", stem="#6fa04a", hill="#14233f", field="#1b3a34", shu="#ff7452", gold="#ffd166",
             go="#a9d15a", ray="#d6f27c",
             beam=".5", star=".8")
DAY = dict(bg="#e3eeea", deep="#c9dfe2", up="#f6faf6", line="#a9c2be", ink="#14234a", mute="#4a5b7c",
           leaf="#6f9f2b", stem="#4d7a35", hill="#bcd6cf", field="#9cc08a", shu="#c93a1c", gold="#a86a00",
           go="#41691b", ray="#f0c33c",
           beam=".5", star="0")


def n(v):
    """Short number."""
    return f"{v:.2f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


def tokens(t):
    return "".join(f"--{k}:{v};" for k, v in t.items())


class Svg:
    def __init__(self, w, h, title, desc, panel=True):
        self.w, self.h, self.title, self.desc, self.panel = w, h, title, desc, panel
        self.used, self.defs, self.css, self.body = {}, [], [], []
        self.leaflet = False

    # -- content ---------------------------------------------------------
    def add(self, *parts):
        self.body.extend(parts)

    def width(self, s, size, font="t", track=0):
        return sum(self.advance(c, font) + track for c in s) * size / 1000

    @staticmethod
    def advance(c, font):
        g = GLYPHS[font]
        return (g.get(c) or g.get(" ") or [500])[0]

    def text(self, x, y, s, size, font="t", cls="ink", anchor="start", track=0, attrs=""):
        g = GLYPHS[font]
        w = self.width(s, size, font, track)
        x -= w / 2 if anchor == "middle" else w if anchor == "end" else 0
        out, pen = [], 0
        for c in s:
            if c != " " and c in g:
                key = f"{font}{ord(c):x}"
                self.used[key] = g[c][1]
                out.append(f'<use href="#{key}"' + (f' x="{pen}"' if pen else "") + "/>")
            pen += self.advance(c, font) + track
        return (f'<g class="{cls}" {attrs} transform="translate({n(float(x))} {n(float(y))}) '
                f'scale({size / 1000:g})">{"".join(out)}</g>')

    def wrap(self, s, size, font, maxw):
        lines, cur = [], ""
        for word in s.split():
            t = f"{cur} {word}".strip()
            if cur and self.width(t, size, font) > maxw:
                lines.append(cur)
                cur = word
            else:
                cur = t
        return lines + [cur]

    def balance(self, s, size, font, maxw):
        """Wrap into the same number of lines, with the narrowest possible width."""
        best = self.wrap(s, size, font, maxw)
        while maxw > 60 and len(w := self.wrap(s, size, font, maxw := maxw - 8)) == len(best):
            best = w
        return best

    # -- motion ----------------------------------------------------------
    def frames(self, name, stops, total, timing="linear", count="infinite", delay=0, extra=""):
        """Keyframes given in seconds. Creates .name{animation} as well."""
        k = "".join(f"{n(round(t / total * 100, 3))}%{{{css}}}" for t, css in stops)
        self.css.append(f"@keyframes {name}{{{k}}}.{name}{{animation:{name} {n(float(total))}s {timing} "
                        f"{n(float(delay))}s {count} both;{extra}}}")

    def show(self, name, start, total, end=None, fade=.25, rise=0):
        """Visible from start to end inside a loop. At rest (reduced motion) it stays visible."""
        end = end if end is not None else total - .5
        off = f"opacity:0;transform:translateY({rise}px)" if rise else "opacity:0"
        on = "opacity:1;transform:none" if rise else "opacity:1"
        self.frames(name, [(0, off), (max(start, .001), off), (start + fade, on), (end, on),
                           (min(end + .3, total), off), (total, off)], total)

    # -- plants ----------------------------------------------------------
    def leaf(self, leaflets, length, cls="leaf", bend=.12, size=None):
        """A pinnate sansho leaf growing along +x: pairs of leaflets and one at the tip."""
        self.leaflet = True
        pairs = max(0, (leaflets - 1) // 2)
        odd = 1 if leaflets % 2 else 2
        size = size or length / (pairs * .62 + 1.5) * .95
        tip = length - size * .9
        end = (tip, -bend * tip)

        def at(t):
            return t * end[0], -bend * t * t * tip

        out = [f'<path class="rachis" d="M0 0Q{n(tip / 2)} 0 {n(end[0])} {n(end[1])}"/>']
        for i in range(pairs):
            t = (i + 1) / (pairs + .55)
            x, y = at(t)
            k = size * (.72 + .28 * math.sin(math.pi * min(1, t * .9 + .1))) / 100
            tilt = -math.degrees(math.atan2(2 * bend * t, 1))
            for side in (-1, 1):
                out.append(f'<use href="#lf" transform="translate({n(x)} {n(y)}) '
                           f'rotate({n(tilt + side * 58)}) scale({n(k)[:5]})"/>')
        tilt = -math.degrees(math.atan2(2 * bend, 1))
        for a in ([0] if odd == 1 else [-24, 24]):
            out.append(f'<use href="#lf" transform="translate({n(end[0])} {n(end[1])}) '
                       f'rotate({n(tilt + a)}) scale({n(size * 1.08 / 100)[:5]})"/>')
        return f'<g class="{cls}">{"".join(out)}</g>'

    def thorns(self, x, y, angle, size=11):
        """The pair of thorns at the base of each leaf."""
        one = f"M-{n(size * .32)} 0Q0 -{n(size * .45)} {n(size * .1)} -{n(float(size))}Q{n(size * .3)} -{n(size * .4)} {n(size * .36)} 0Z"
        return (f'<g class="gold" transform="translate({n(x)} {n(y)}) rotate({n(angle)})">'
                f'<path d="{one}" transform="rotate(-24)"/><path d="{one}" transform="rotate(156)"/></g>')

    # -- output ----------------------------------------------------------
    def render(self):
        glyphs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in sorted(self.used.items()))
        if self.leaflet:
            glyphs += ('<g id="lf"><path d="M0 0C18-30 62-34 100 0C62 34 18 30 0 0Z"/>'
                       '<path class="rib" d="M8 0H84"/></g>')
        fills = "".join(f".{k}{{fill:var(--{k})}}.s-{k}{{stroke:var(--{k});fill:none}}"
                        for k in ("bg", "deep", "up", "line", "ink", "mute", "leaf", "stem", "hill", "field", "shu", "gold", "go"))
        css = (f":root{{{tokens(NIGHT)}}}@media (prefers-color-scheme:light){{:root{{{tokens(DAY)}}}}}{fills}"
               ".rachis{fill:none;stroke:var(--stem);stroke-width:2;stroke-linecap:round}"
               ".rib{fill:none;stroke:var(--bg);stroke-width:3;opacity:.45}"
               + "".join(self.css) +
               "@media (prefers-reduced-motion:reduce){*{animation:none!important}.motion{display:none}}")
        clip = f'<clipPath id="panel"><rect width="{self.w}" height="{self.h}" rx="18"/></clipPath>'
        body = "".join(self.body)
        if self.panel:
            body = f'<g clip-path="url(#panel)"><rect class="bg" width="{self.w}" height="{self.h}"/>{body}</g>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-labelledby="t d"><title id="t">{escape(self.title)}</title>'
                f'<desc id="d">{escape(self.desc)}</desc><style>{css}</style>'
                f'<defs>{clip if self.panel else ""}{glyphs}{"".join(self.defs)}</defs>{body}</svg>\n')
