# SPDX-FileCopyrightText: Auny LLC and contributors
# SPDX-License-Identifier: MIT
"""Offline checks that keep the README design, agent files and workflows in shape."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
HEADING = re.compile(
    r'<a id="([a-z0-9-]+)"></a>\n\n## <picture><source media="\(prefers-color-scheme: light\)" '
    r'srcset="docs/readme/section-(\d\d)-light\.svg"><img src="docs/readme/section-(\d\d)\.svg" '
    r'alt="(\d\d) / ([^"]+)" width="550" height="40"></picture>'
)



class Readme(unittest.TestCase):
    def test_every_section_heading_is_a_numbered_image_with_anchor(self):
        h2 = [line for line in README.splitlines() if line.startswith("## ")]
        found = HEADING.findall(README)
        self.assertEqual(len(found), len(h2), "every H2 is an image heading with an anchor above it")
        for i, (anchor, light, dark, alt_num, name) in enumerate(found, 1):
            num = f"{i:02d}"
            self.assertEqual({light, dark, alt_num}, {num}, f"heading {name} is numbered {num}")
            for suffix in ("", "-light"):
                svg = (ROOT / f"docs/readme/section-{num}{suffix}.svg").read_text(encoding="utf-8")
                self.assertIn(f"<title id=\"label\">{num} / {name}</title>", svg)

    def test_wordmark_and_divider_exist(self):
        for name in ("wordmark-dark.svg", "wordmark-light.svg", "divider.svg"):
            self.assertTrue((ROOT / "docs/readme" / name).is_file(), name)

    def test_local_links_resolve(self):
        for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", README):
            if "://" not in target:
                self.assertTrue((ROOT / target).exists(), target)


class Prose(unittest.TestCase):
    def test_claude_md_imports_agents_md(self):
        lines = (ROOT / "CLAUDE.md").read_text(encoding="utf-8").splitlines()
        self.assertIn("@AGENTS.md", lines)


class Workflows(unittest.TestCase):
    def test_actions_are_pinned_to_a_commit(self):
        for path in (ROOT / ".github/workflows").glob("*.yml"):
            for ref in re.findall(r"uses:\s*\S+@(\S+)", path.read_text(encoding="utf-8")):
                self.assertRegex(ref, r"^[0-9a-f]{40}$", f"{path.name} pins {ref}")


if __name__ == "__main__":
    unittest.main()
