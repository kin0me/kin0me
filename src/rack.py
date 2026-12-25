"""The tools I use, mounted in a rack. A small leaf marks the open source ones.

Networks and security share the first unit: two panels that overlap on the vendors doing both.
"""
from icons import icon
from kit import Svg, n

LEAF, PLAIN = True, False
FUSED = [
    ("Networks", [("juniper", "Juniper", PLAIN), ("aruba", "Aruba", PLAIN), ("ubiquiti", "Ubiquiti", PLAIN), ("tplink", "TP-Link", PLAIN), ("netgear", "Netgear", PLAIN)]),
    ("Both", [("opnsense", "OPNsense", LEAF), ("fortinet", "Fortinet", PLAIN), ("paloalto", "Palo Alto", PLAIN), ("checkpoint", "Check Point", PLAIN),
              ("cisco", "Cisco", PLAIN), ("wireshark", "Wireshark", LEAF)]),
    ("Security", [("wazuh", "Wazuh", LEAF), ("crowdstrike", "CrowdStrike", PLAIN), ("elastic", "Elastic", LEAF), ("splunk", "Splunk", PLAIN),
                  ("sentinel", "Microsoft Sentinel", PLAIN), ("rapid7", "Rapid7", PLAIN), ("eset", "ESET", PLAIN), ("kali", "Kali Linux", LEAF)]),
]
UNITS = [
    ("Servers", [("esxi", "ESXi", PLAIN), ("proxmox", "Proxmox", LEAF), ("windows", "Windows Server", PLAIN), ("linux", "Linux", LEAF),
                 ("ubuntu", "Ubuntu", LEAF), ("suse", "SUSE", LEAF), ("kubernetes", "Kubernetes", LEAF), ("docker", "Docker", LEAF)]),
    ("Cloud", [("aws", "AWS", PLAIN), ("azure", "Azure", PLAIN), ("googlecloud", "Google Cloud", PLAIN), ("cloudflare", "Cloudflare", PLAIN),
               ("vercel", "Vercel", PLAIN), ("infomaniak", "Infomaniak", PLAIN), ("railway", "Railway", PLAIN)]),
    ("Databases", [("mysql", "MySQL", LEAF), ("mariadb", "MariaDB", LEAF), ("postgresql", "PostgreSQL", LEAF), ("sqlite", "SQLite", LEAF), ("redis", "Redis", LEAF)]),
    ("CI/CD", [("azuredevops", "Azure DevOps", PLAIN), ("githubactions", "GitHub Actions", PLAIN), ("gitlab", "GitLab", LEAF), ("jenkins", "Jenkins", LEAF),
               ("ansible", "Ansible", LEAF), ("terraform", "Terraform", PLAIN)]),
    ("AI, automation", [("claudecode", "Claude Code", PLAIN), ("codex", "Codex", LEAF), ("opencode", "OpenCode", LEAF),
                        ("n8n", "n8n", PLAIN), ("ollama", "Ollama", LEAF), ("hermes", "Hermes", LEAF)]),
]


def summary():
    return ". ".join(f"{'Networks and security' if name == 'Both' else name}: {', '.join(t for _, t, _ in items)}"
                     for name, items in FUSED + UNITS) + ". A leaf marks the open source tools."


def rack(compact):
    W = 420 if compact else 840
    per, tile, x0, size, step = (5, 78, 15, 12.5, 13) if compact else (8, 77, 206, 13.5, 14)
    s = Svg(W, 10, "Technologies and services I use", summary())
    s.leaflet = True
    s.css.append("@keyframes slide{from{opacity:0;transform:translateX(-40px)}}@keyframes led{50%{opacity:.2}}.led{animation:led 1.7s steps(1) infinite}"
                 "@keyframes glow{0%,16%,to{fill:var(--ink)}7%{fill:var(--ray)}}.glow{fill:var(--ink);animation:glow 9s linear infinite}")

    def lines(label):
        return s.wrap(label, size, "t", tile - 3)

    def height(items):
        rows = [items[i:i + per] for i in range(0, len(items), per)]
        return [(56 if compact else 66) + (step if any(len(lines(t)) > 1 for _, t, _ in row) else 0) for row in rows], (28 if compact else 0)

    def unit(name, items, y, r, lamps):
        heights, head = height(items)
        h = sum(heights) + head
        out = []
        for k in range(3):
            lx, ly = (W - 58 + k * 13, y + 18) if compact else (29, y + h / 2 - 13 + k * 13)
            out.append(f'<circle class="{lamps[k]} led" style="animation-delay:-{n((r * 5 + k * 7) % 17 / 10)}s" cx="{lx}" cy="{n(ly)}" r="3"/>')
        out.append(s.text(26 if compact else 44, y + (24 if compact else h / 2 + 6), name, 16 if compact else 17.5, "d", "ink"))
        top = y + head
        for row, rh in enumerate(heights):
            for col, (ic, label, free) in enumerate(items[row * per:(row + 1) * per]):
                x, cy = x0 + tile * (col + .5), top + (20 if compact else 25)
                out.append(f'<g class="glow" style="animation-delay:{n(1.6 + col * .3 + r * .2)}s">{icon(ic, x, cy, 25 if compact else 30, None)}</g>')
                out += [s.text(x, cy + (28 if compact else 33) + i * step, part, size, "t", "mute", "middle") for i, part in enumerate(lines(label))]
                if free:
                    out.append(f'<use href="#lf" class="leaf" transform="translate({n(x + 17)} {n(cy - 7)}) rotate(-48) scale(.14)"/>')
            top += rh
        return "".join(out), h

    gap, y, total = 6, 14, len(FUSED) + len(UNITS)

    def slide(r):
        return f'<g style="animation:slide .5s cubic-bezier(.2,.9,.3,1) {n(.1 + (total - 1 - r) * .12)}s both">'

    # networks and security: two panels, one shared floor
    lamps = (("leaf",) * 3, ("leaf", "gold", "leaf"), ("gold",) * 3)
    parts, edges = [], [y]
    for r, (name, items) in enumerate(FUSED):
        body, h = unit(name, items, edges[-1] + 4, r, lamps[r])
        parts.append(body)
        edges.append(edges[-1] + h + 8)
    s.add(slide(1))
    for cls, a, b, x in (("leaf", 0, 2, 12), ("gold", 1, 3, 18)):
        box = f'x="{x}" y="{edges[a]}" width="{W - 30}" height="{edges[b] - edges[a]}" rx="10"'
        s.add(f'<rect class="{cls}" {box} opacity=".13"/><rect class="s-{cls}" {box} stroke-width="1.500" opacity=".75"/>')
    s.add(*parts, "</g>")
    y = edges[-1] + gap + 4
    for r, (name, items) in enumerate(UNITS, len(FUSED)):
        body, h = unit(name, items, y, r, ("leaf", "leaf", "gold"))
        s.add(slide(r), f'<rect class="up" x="12" y="{y}" width="{W - 24}" height="{h}" rx="8"/>', body, "</g>")
        y += h + gap
    x = 26 if compact else 28
    s.add(f'<use href="#lf" class="leaf" transform="translate({x} {y + 20}) rotate(-35) scale(.19)"/>',
          s.text(x + 26, y + 20, "open source, my favourite kind", 16, "t", "go"))
    s.h = round(y + 36)
    return s
