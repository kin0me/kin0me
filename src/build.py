"""Draws every image of the profile. Standard library only: python3 src/build.py"""
from garden import languages, name, quotes, year
from hero import hero
from honeypot import button, honeypot
from incident import incident
from kit import ROOT
from stack import stack

SCENES = {"hero": hero, "incident": incident, "stack": stack, "name": name, "year": year,
          "languages": languages, "quotes": quotes, "honeypot": honeypot}
BUTTONS = {"linkedin": ("LinkedIn", "in", "go"), "aisoc": ("AI SOC", "agent", "go"),
           "ssh": ("22 ssh", "servers", "shu"), "mysql": ("3306 mysql", "mysql", "shu"),
           "k8s": ("6443 kubernetes", "kubernetes", "shu"), "prompt": ("prompt injection", "bubble", "shu")}


def main():
    out = ROOT / "assets"
    out.mkdir(exist_ok=True)
    for key, draw in SCENES.items():
        (out / f"{key}.svg").write_text(draw(False).render(), "utf-8")
        (out / f"{key}-small.svg").write_text(draw(True).render(), "utf-8")
    for key, spec in BUTTONS.items():
        (out / f"button-{key}.svg").write_text(button(*spec).render(), "utf-8")


if __name__ == "__main__":
    main()
