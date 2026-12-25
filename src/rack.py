"""The tools I use, mounted in a rack. A small leaf marks the open source ones."""
from icons import icon
from kit import Svg, n

LEAF, PLAIN = True, False
UNITS = [
    ("Networks", [("opnsense", "OPNsense", LEAF), ("paloalto", "Palo Alto", PLAIN), ("cisco", "Cisco", PLAIN),
                  ("checkpoint", "Check Point", PLAIN), ("cloudflare", "Cloudflare", PLAIN)]),
    ("Servers", [("esxi", "ESXi", PLAIN), ("linux", "Linux", LEAF), ("kubernetes", "Kubernetes", LEAF), ("docker", "Docker", LEAF)]),
    ("Cloud", [("aws", "AWS", PLAIN), ("azure", "Azure", PLAIN), ("vercel", "Vercel", PLAIN), ("railway", "Railway", PLAIN)]),
    ("Databases", [("mysql", "MySQL", LEAF), ("postgresql", "PostgreSQL", LEAF)]),
    ("CI/CD", [("azuredevops", "Azure DevOps", PLAIN), ("jenkins", "Jenkins", LEAF), ("githubactions", "GitHub Actions", PLAIN),
               ("ansible", "Ansible", LEAF), ("terraform", "Terraform", PLAIN)]),
    ("Security", [("wazuh", "Wazuh", LEAF), ("elastic", "Elastic", LEAF), ("rapid7", "Rapid7", PLAIN), ("kali", "Kali Linux", LEAF), ("eset", "ESET", PLAIN)]),
    ("AI, automation", [("claudecode", "Claude Code", PLAIN), ("codex", "Codex", LEAF), ("opencode", "OpenCode", LEAF),
                        ("n8n", "n8n", PLAIN), ("ollama", "Ollama", LEAF), ("hermes", "Hermes", LEAF)]),
]


def rack(compact):
    per = 4 if compact else 6
    tile, line = (94, 62) if compact else (101, 74)
    heights = [(34 if compact else 0) + -(-len(items) // per) * line for _, items in UNITS]
    W = 420 if compact else 840
    top, gap = 14, 6
    H = top + sum(heights) + gap * len(UNITS) + 40
    s = Svg(W, H, "Technologies and services I use",
            ". ".join(f"{name}: {', '.join(t for _, t, _ in items)}" for name, items in UNITS) + ". Open source tools carry a small leaf.")
    s.leaflet = True
    s.css.append("@keyframes slide{from{opacity:0;transform:translateX(-40px)}}@keyframes led{50%{opacity:.2}}.led{animation:led 1.7s steps(1) infinite}"
                 "@keyframes glow{0%,16%,to{fill:var(--ink)}7%{fill:var(--ray)}}.glow{fill:var(--ink);animation:glow 9s linear infinite}")
    y = top
    for r, ((name, items), h) in enumerate(zip(UNITS, heights)):
        s.add(f'<g style="animation:slide .5s cubic-bezier(.2,.9,.3,1) {n(.1 + (len(UNITS) - 1 - r) * .14)}s both">'
              f'<rect class="up" x="12" y="{y}" width="{W - 24}" height="{h}" rx="8"/>')
        ly = y + (24 if compact else h / 2 + 6)
        for k in range(3):
            lx, lyy = (W - 58 + k * 13, y + 18) if compact else (28, y + h / 2 - 13 + k * 13)
            s.add(f'<circle class="{("leaf", "leaf", "gold")[k]} led" style="animation-delay:-{n((r * 5 + k * 7) % 17 / 10)}s" cx="{lx}" cy="{n(lyy)}" r="3"/>')
        s.add(s.text(26 if compact else 44, ly, name, 16 if compact else 18, "d", "ink"))
        for i, (ic, label, free) in enumerate(items):
            col, row = i % per, i // per
            x = (22 if compact else 222) + tile * (col + .5)
            cy = y + (34 + row * line + 21 if compact else 28)
            s.add(f'<g class="glow" style="animation-delay:{n(1.6 + col * .35 + r * .2)}s">{icon(ic, x, cy, 27 if compact else 31, None)}</g>',
                  s.text(x, cy + (32 if compact else 36), label, 13 if compact else 14.5, "t", "mute", "middle"))
            if free:
                s.add(f'<use href="#lf" class="leaf" transform="translate({n(x + 19)} {n(cy - 7)}) rotate(-48) scale(.15)"/>')
        s.add("</g>")
        y += h + gap
    x = 26 if compact else 28
    s.add(f'<use href="#lf" class="leaf" transform="translate({x} {y + 20}) rotate(-35) scale(.19)"/>',
          s.text(x + 26, y + 20, "open source, my favourite kind", 16, "t", "go"))
    return s
