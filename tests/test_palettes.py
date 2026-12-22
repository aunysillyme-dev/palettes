# SPDX-FileCopyrightText: Auny LLC and contributors
# SPDX-License-Identifier: MIT
"""Offline tests for the palette validator, color math and generated files."""

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate  # noqa: E402
from colorlib import contrast, oklch  # noqa: E402

BASE = json.loads((ROOT / "palettes.json").read_text(encoding="utf-8"))


def check(data):
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "palettes.json").write_text(json.dumps(data), encoding="utf-8")
        return validate.validate(Path(tmp))


class ColorMath(unittest.TestCase):
    def test_contrast_extremes(self):
        self.assertAlmostEqual(contrast("#000000", "#FFFFFF"), 21.0, places=2)
        self.assertAlmostEqual(contrast("#777777", "#777777"), 1.0, places=2)

    def test_oklch_white(self):
        L, C, _ = oklch("#FFFFFF")
        self.assertAlmostEqual(L, 1.0, places=3)
        self.assertLess(C, 0.001)


class Validator(unittest.TestCase):
    def test_repository_data_is_valid(self):
        self.assertGreaterEqual(validate.validate(ROOT), 1)

    def bad(self, mutate, message):
        data = copy.deepcopy(BASE)
        mutate(data["palettes"][0])
        with self.assertRaises(validate.Invalid) as ctx:
            check(data)
        self.assertIn(message, str(ctx.exception))

    def test_rejects_closed_license(self):
        self.bad(lambda p: p["source"].update(license="All rights reserved"), "license must be one of")

    def test_rejects_consent_without_link(self):
        def m(p):
            p["source"]["permission"] = "consent"
            p["source"].pop("license")
        self.bad(m, "consent_url")

    def test_rejects_original_by_someone_else(self):
        self.bad(lambda p: p["source"].update(permission="original"), "original palette must be by its author")

    def test_rejects_failing_contrast_claim(self):
        self.bad(lambda p: p["pairs"].append({"fg": "yellow-600", "bg": "paper", "min": 4.5}), "below 4.5:1")

    def test_rejects_lowercase_hex(self):
        self.bad(lambda p: p["colors"][0].update(hex="#fffcf0"), "uppercase")

    def test_rejects_stops_outside_gradients(self):
        self.bad(lambda p: p.update(stops=[{"color": "paper", "position": 0}]), "only gradients")

    def test_gradient_positions_are_increasing_percentages(self):
        p = copy.deepcopy(BASE["palettes"][0])
        p["kind"] = "gradient"
        p["stops"] = [{"color": "paper", "position": 0},
                      {"color": "yellow-600", "position": 42.5},
                      {"color": "paper", "position": 100}]
        validate.palette(p, set())
        for index, position in [(0, False), (0, True), (0, -0.1), (1, 0), (2, 10), (2, 100.1)]:
            with self.subTest(index=index, position=position):
                invalid = copy.deepcopy(p)
                invalid["stops"][index]["position"] = position
                with self.assertRaisesRegex(validate.Invalid, "stop positions"):
                    validate.palette(invalid, set())


class Build(unittest.TestCase):
    def test_generated_files_are_current(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_no_em_dashes(self):
        for path in ROOT.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".json", ".py", ".css", ".svg", ".yml"} and ".git" not in path.parts:
                self.assertNotIn(chr(0x2014), path.read_text(encoding="utf-8"), str(path))


if __name__ == "__main__":
    unittest.main()
