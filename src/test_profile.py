"""python3 -m unittest discover src"""
import unittest
import xml.dom.minidom
from datetime import date

import build
import contributions
import knock


def issue(number, title, login):
    return {"number": number, "title": title, "author": {"login": login}, "createdAt": "2026-12-25T21:00:00Z"}


class Knock(unittest.TestCase):
    empty = {"total": 0, "last": []}

    def test_records_known_ports(self):
        log, replies = knock.harvest([issue(2, "probe: mysql", "octocat"), issue(1, "probe: ssh", "hubot")], self.empty)
        self.assertEqual([v["user"] for v in log["last"]], ["octocat", "hubot"])
        self.assertEqual((log["total"], set(replies)), (2, {1, 2}))

    def test_ignores_everything_else(self):
        bad = [issue(1, "probe: rdp", "a"), issue(2, "Bug report", "b"), issue(3, "probe: ssh; rm -rf /", "c"),
               issue(4, "probe: ssh", "<script>"), issue(5, "probe: ssh", "app/bot"), {"number": 6, "title": "probe: ssh", "author": None}]
        self.assertEqual(knock.harvest(bad, self.empty), (self.empty, {}))

    def test_one_line_per_visitor_and_a_short_log(self):
        log, _ = knock.harvest([issue(i, "probe: ssh", f"user{i % 9}") for i in range(1, 30)], self.empty)
        self.assertEqual((log["total"], len(log["last"]), len({v["user"] for v in log["last"]})), (29, 6, 6))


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
