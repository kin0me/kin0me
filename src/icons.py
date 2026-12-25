"""24x24 icons. Line icons are drawn here, brand marks are single-colour outlines of equal optical weight."""
import json

from kit import ROOT

BRANDS = json.loads((ROOT / "src" / "brands.json").read_text("utf-8"))
LINES = {
    "firewall": "M3 5h18v14H3zM3 9.7h18M3 14.3h18M9 5v4.7M15 5v4.7M6 9.7v4.6M12 9.7v4.6M18 9.7v4.6M9 14.3V19M15 14.3V19",
    "switching": "M3 8h15M14 4l4 4-4 4M21 16H6M10 12l-4 4 4 4",
    "routing": "M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18M12 10.5V6M10 8l2-2 2 2M12 13.5V18M10 16l2 2 2-2M6 12h4.5M8.500 10l2 2-2 2M18 12h-4.500M15.500 10l-2 2 2 2",
    "servers": "M4 4h16v6.500H4zM4 13.500h16V20H4zM7.500 7.200h.01M7.500 16.700h.01M11 7.200h6M11 16.700h6",
    "virtual": "M4 9h11v11H4zM8.500 9V4.500H20V16h-5",
    "cloud": "M7 19a4.500 4.500 0 0 1-.6-8.960A6 6 0 0 1 18 9.500a4.800 4.800 0 0 1-.8 9.500Z",
    "database": "M4.500 6c0-1.700 3.400-3 7.500-3s7.500 1.300 7.500 3s-3.400 3-7.500 3s-7.500-1.300-7.500-3v12c0 1.700 3.400 3 7.500 3s7.500-1.300 7.500-3V6M4.500 12c0 1.700 3.400 3 7.500 3s7.500-1.300 7.500-3",
    "cicd": "M12 12C10 8.500 8.500 7.500 6.800 7.500a4.500 4.500 0 0 0 0 9C8.500 16.500 10 15.500 12 12s3.500-4.500 5.200-4.500a4.500 4.500 0 0 1 0 9C15.500 16.500 14 15.500 12 12",
    "security": "M12 3l8 3v5.500c0 5-3.400 8-8 9.500c-4.600-1.500-8-4.500-8-9.500V6zM8.500 11.800l2.500 2.500 4.500-4.800",
    "agent": "M5 8h14v10.500H5zM12 8V4.500M12 4h.01M9.500 12v2M14.500 12v2M2.500 12v3M21.500 12v3",
    "policy": "M5 3.500h14v17H5zM8.500 8.500l1.300 1.300 2.200-2.500M8.500 14.500l1.300 1.300 2.200-2.500M14.500 9h1.500M14.500 15h1.500",
    "human": "M12 4a4 4 0 1 0 0 8a4 4 0 0 0 0-8M4.500 20.500c.5-4 3.500-6 7.500-6s7 2 7.500 6",
    "alert": "M12 3.500L22 20H2zM12 10v4.500M12 17.300h.01",
}


def icon(name, x, y, size, cls="ink", weight=1.8):
    """Icon centred on x, y."""
    k = size / 24
    t = f'transform="translate({x - size / 2:.1f} {y - size / 2:.1f}) scale({k:.3f})"'
    if name in BRANDS:
        d, rule = BRANDS[name]  # centred outline, about 310 units tall
        fill = f'class="{cls}" ' if cls else ""
        return f'<path {fill}transform="translate({x:.1f} {y:.1f}) scale({size / 310:.4f})" fill-rule="{rule}" d="{d}"/>'
    return (f'<path class="s-{cls}" {t} stroke-width="{weight}" stroke-linecap="round" stroke-linejoin="round" '
            f'd="{LINES[name]}"/>')
