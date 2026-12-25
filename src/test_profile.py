"""python3 -m unittest discover src"""
import unittest
import xml.dom.minidom
from datetime import date

import build
import contributions


class Calendar(unittest.TestCase):
    def test_refuses_an_unknown_layout(self):
        with self.assertRaises(SystemExit):
            contributions.parse("<html></html>")


class Images(unittest.TestCase):
    def test_every_scene_is_valid_and_self_contained(self):
        for key, draw in build.SCENES.items():
            for compact in (False, True):
                svg = draw(compact).render()
                with self.subTest(key, compact=compact):
                    xml.dom.minidom.parseString(svg)
                    rest = svg.replace("http://www.w3.org/2000/svg", "")
                    for word in ("http", "<script", "@import", "<image", "foreignObject"):
                        self.assertNotIn(word, rest)

    def test_quotes_change_with_the_day(self):
        a, b = (build.quotes(False, date(2026, 1, d)).render() for d in (1, 2))
        self.assertNotEqual(a, b)


if __name__ == "__main__":
    unittest.main()
