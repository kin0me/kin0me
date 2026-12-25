"""What I do, as four floors: built from the ground up, then scanned from the top down."""
from icons import icon
from kit import Svg, n

LAYERS = [  # top to bottom
    ("Defence", [("security", "Security"), ("agent", "Agentic AI")]),
    ("Platform", [("kubernetes", "Kubernetes"), ("mysql", "MySQL"), ("cicd", "CI/CD")]),
    ("Compute", [("servers", "Servers"), ("virtual", "Virtualisation"), ("cloud", "Cloud")]),
    ("Network", [("firewall", "Firewalls"), ("switching", "Switching"), ("routing", "Routing")]),
]
T = 9.0


def stack(compact):
    W, H = (420, 852) if compact else (840, 600)
    s = Svg(W, H, "What I do: network, compute, platform and defence",
            "Four stacked floors. Network: firewalls, switching, routing. Compute: servers, virtualisation, cloud. "
            "Platform: Kubernetes, MySQL, CI/CD. Defence: security, agentic AI. A scan plane moves through all of them.")
    cx, cy0, hw, hh, gap, th = (210, 116, 186, 54, 118, 12) if compact else (232, 122, 206, 62, 126, 14)

    def rhomb(cy, w=hw, h=hh, x=cx):
        return f"M{x - w} {n(cy)}L{x} {n(cy - h)}L{x + w} {n(cy)}L{x} {n(cy + h)}Z"

    s.css.append("@keyframes flow{to{stroke-dashoffset:-28}}.flow{animation:flow 1.1s linear infinite}"
                 ".slab{fill:var(--up)}.side{fill:var(--line)}.side2{fill:var(--line);opacity:.72}")
    bottom = cy0 + gap * 3
    dy = bottom - cy0
    s.frames("scan", [(0, "transform:translateY(-26px);opacity:0"), (.5, "opacity:1"), (6.6, f"opacity:1;transform:translateY({dy}px)"),
                      (7.2, f"opacity:0;transform:translateY({dy + 10}px)"), (T, f"opacity:0;transform:translateY({dy + 10}px)")], T, delay=3)
    for li in range(3, -1, -1):
        name, items = LAYERS[li]
        cy = cy0 + gap * li
        hot = li == 0
        s.add(f'<g style="animation:drop .7s cubic-bezier(.3,1.2,.5,1) {n(.2 + (3 - li) * .6)}s both">')
        # links to the floor below
        if li < 3:
            for dx in (-hw + 12, hw - 12):
                s.add(f'<path class="s-line" stroke-width="3" d="M{cx + dx} {cy + 6}v{gap - 6}"/>'
                      f'<path class="s-{"leaf" if dx < 0 else "gold"} flow" stroke-width="3" stroke-linecap="round" stroke-dasharray="4 24" '
                      f'd="M{cx + dx} {cy + (gap if dx < 0 else 6)}v{-gap + 6 if dx < 0 else gap - 6}"/>')
        s.add(f'<path class="side" d="M{cx - hw} {cy}L{cx} {cy + hh}v{th}L{cx - hw} {cy + th}Z"/>'
              f'<path class="side2" d="M{cx + hw} {cy}L{cx} {cy + hh}v{th}L{cx + hw} {cy + th}Z"/>'
              f'<path class="slab" d="{rhomb(cy)}"/><path class="s-{"leaf" if hot else "line"}" stroke-width="{2.5 if hot else 1.5}" d="{rhomb(cy)}"/>')
        step = hw * (.62 if len(items) == 3 else .7)
        xs = [cx + (i - (len(items) - 1) / 2) * step for i in range(len(items))]
        ys = [cy, cy + (24 if compact else 30), cy] if len(items) == 3 else [cy, cy]  # middle block steps forward
        wire = "M" + "L".join(f"{n(x)} {y}" for x, y in zip(xs, ys))
        s.add(f'<path class="s-line" stroke-width="2.5" d="{wire}"/>'
              f'<path class="s-leaf flow" stroke-width="3" stroke-linecap="round" stroke-dasharray="4 24" d="{wire}"/>')
        hit = .5 + 6.1 * li / 3
        for i, (ic, _) in enumerate(items):
            cy = ys[i]
            x, w, h, up = xs[i], (30 if compact else 36), (10 if compact else 12), (34 if compact else 40)
            col = ("stem", "leaf") if hot else ("line", "up")
            s.frames(f"b{li}{i}", [(0, "opacity:0"), (max(.01, hit - .1), "opacity:0"), (hit + .1, "opacity:1"), (hit + 1.3, "opacity:0"), (T, "opacity:0")], T, delay=3)
            face = f"M{n(x - w)} {cy - up}L{n(x)} {cy - up + h}V{cy + h}L{n(x - w)} {cy}Z"
            face2 = f"M{n(x + w)} {cy - up}L{n(x)} {cy - up + h}V{cy + h}L{n(x + w)} {cy}Z"
            top = rhomb(cy - up, w, h, round(x))
            s.add(f'<path class="hill" d="{face}"/><path class="deep" d="{face2}"/><path class="{col[0]}" d="{top}"/>'
                  f'<path class="s-line" stroke-width="1.5" stroke-linejoin="round" d="{face}{face2}{top}"/>'
                  f'<g class="b{li}{i} motion"><path class="ray" d="{top}"/><path class="s-gold" stroke-width="2" stroke-linejoin="round" d="{face}{face2}"/></g>')
            # icon standing on the block, on a small plate
            r = 17 if compact else 20
            s.add(f'<circle class="{"leaf" if hot else "ink"}" cx="{n(x)}" cy="{cy - up - r + 5}" r="{r}"/>',
                  icon(ic, x, cy - up - r + 5, r * 1.16, "bg", 2))
        s.add("</g>")
    s.css.append("@keyframes drop{from{opacity:0;transform:translateY(-70px)}}.ray{fill:var(--ray)}")
    s.add(f'<g class="motion"><g class="scan"><path d="{rhomb(cy0, hw + 10, hh + 3)}" style="fill:var(--ray);opacity:.16"/>'
          f'<path class="s-gold" stroke-width="2.500" d="{rhomb(cy0, hw + 10, hh + 3)}"/></g></g>')
    # labels: every icon is named
    for li, (name, items) in enumerate(LAYERS):
        cy = cy0 + gap * li
        c = "go" if li == 0 else "ink"
        x, y = (24, bottom + hh + 58 + li * 70) if compact else (486, cy + 1)
        if not compact:
            s.add(f'<path class="s-line" stroke-width="1.500" d="M{cx + hw + 8} {cy - 7}H{x - 12}"/>')
        s.add(s.text(x, y, name, 21 if compact else 25, "d", c))
        for ic, label in items:
            size = 16 if compact else 17
            s.add(icon(ic, x + 10, y + 24, 19, "go", 2), s.text(x + 25, y + 30, label, size, "t", "ink"))
            x += 25 + s.width(label, size) + (13 if compact else 17)
    return s
