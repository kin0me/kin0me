"""Draws every image of the profile. Standard library only: python3 src/build.py"""
from garden import languages, name, quotes, year
from hero import hero
from hobbies import button, hobbies
from incident import incident
from kit import ROOT
from rack import rack
from stack import stack

SCENES = {"hero": hero, "incident": incident, "stack": stack, "rack": rack, "name": name, "year": year,
          "languages": languages, "hobbies": hobbies, "quotes": quotes}
BUTTONS = {"linkedin": ("LinkedIn", "in", "go"), "aisoc": ("AI SOC", "agent", "go")}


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
