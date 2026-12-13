"""Check the profile's fictional offline demo with the Python standard library."""

import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "case-studies/resilient-invitation"
DEMO = ROOT / FOLDER
REPO = "https://github.com/AhmedYasser-gu/AhmedYasser-gu"


class Markup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class Showcase(unittest.TestCase):
    def setUp(self):
        self.page = (DEMO / "index.html").read_text(encoding="utf-8")
        self.markup = Markup()
        self.markup.feed(self.page)
        self.markup.close()

    def test_profile_and_study_links(self):
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        study = (DEMO / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"]({REPO}/tree/main/{FOLDER})", profile)
        self.assertIn(f"]({REPO}/raw/refs/heads/main/{FOLDER}/index.html)", study)
        self.assertIn("](index.html)", study)
        self.assertIn("](preview.png)", study)
        self.assertTrue((DEMO / "preview.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))

    def test_demo_is_self_contained(self):
        self.assertNotRegex(self.page.lower(), r"@import|url\s*\(|https?://")
        for tag, attrs in self.markup.tags:
            self.assertNotIn(tag, {"script", "iframe", "embed", "object", "form", "link", "base"})
            self.assertFalse({"src", "srcset", "href", "action", "http-equiv"} & attrs.keys())
            self.assertFalse(any(name.startswith("on") for name in attrs))

    def test_both_modes_share_the_event_details(self):
        tags = self.markup.tags
        radios = [a for t, a in tags if t == "input" and a.get("type") == "radio"]
        self.assertEqual([(a["id"], a["name"], "checked" in a) for a in radios],
                         [("full", "load", True), ("fallback", "load", False)])
        self.assertEqual(sum(a.get("id") == "event" for _, a in tags), 1)
        self.assertIn("fictional event", self.page)
        for tag in ("fieldset", "legend", "details", "summary", "h1"):
            self.assertEqual(sum(t == tag for t, _ in tags), 1)


if __name__ == "__main__":
    unittest.main()
