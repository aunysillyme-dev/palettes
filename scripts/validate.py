# SPDX-FileCopyrightText: Auny LLC and contributors
# SPDX-License-Identifier: MIT
"""Validate palettes.json offline: shape, hex values, rights and every declared contrast pair."""

import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from colorlib import HEX, contrast  # noqa: E402

OPEN_LICENSES = {"MIT", "Apache-2.0", "CC0-1.0", "CC-BY-4.0"}
KINDS = {"set", "scale", "gradient"}
PERMISSIONS = {"original", "license", "consent"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


class Invalid(ValueError):
    pass


def require(ok, msg):
    if not ok:
        raise Invalid(msg)


def text(v, field):
    require(isinstance(v, str) and v.strip(), f"{field}: expected nonempty text")


def https(v, field):
    text(v, field)
    require(v.startswith("https://") and " " not in v, f"{field}: expected an https link")


def palette(p, seen):
    require(isinstance(p, dict), "palette must be an object")
    allowed = {"id", "name", "kind", "description", "author", "added", "colors", "stops", "pairs", "tags", "source"}
    require(set(p) <= allowed, f"unknown fields: {sorted(set(p) - allowed)}")
    for f in ("id", "name", "kind", "description", "author", "added", "colors", "pairs", "tags", "source"):
        require(f in p, f"missing field: {f}")
    pid = p["id"]
    require(isinstance(pid, str) and SLUG.fullmatch(pid) and pid not in seen, f"bad or duplicate id: {pid}")
    seen.add(pid)
    where = f"palette {pid}"
    text(p["name"], f"{where} name")
    text(p["description"], f"{where} description")
    require(p["kind"] in KINDS, f"{where}: kind must be one of {sorted(KINDS)}")
    require(isinstance(p["author"], str) and SLUG.fullmatch(p["author"]), f"{where}: author must be a GitHub login")
    added = date.fromisoformat(p["added"])
    require(added <= date.today(), f"{where}: added date is in the future")

    names = set()
    require(isinstance(p["colors"], list) and p["colors"], f"{where}: colors must be a nonempty list")
    for c in p["colors"]:
        require(set(c) == {"name", "hex", "role"}, f"{where}: each color needs name, hex, role")
        require(SLUG.fullmatch(c["name"]) and c["name"] not in names, f"{where}: bad or duplicate color name {c['name']}")
        names.add(c["name"])
        require(HEX.fullmatch(c["hex"]), f"{where}: {c['name']} hex must be #RRGGBB uppercase")
        text(c["role"], f"{where} {c['name']} role")

    if p["kind"] == "gradient":
        stops = p.get("stops")
        require(isinstance(stops, list) and len(stops) >= 2, f"{where}: a gradient needs at least two stops")
        last = -1
        for s in stops:
            require(set(s) == {"color", "position"}, f"{where}: each stop needs color and position")
            require(s["color"] in names, f"{where}: stop color {s['color']} is not in colors")
            position = s["position"]
            require(type(position) in (int, float) and 0 <= position <= 100 and last < position,
                    f"{where}: stop positions must rise from 0 to 100")
            last = position
    else:
        require("stops" not in p, f"{where}: only gradients have stops")

    require(isinstance(p["pairs"], list), f"{where}: pairs must be a list")
    for pair in p["pairs"]:
        require(set(pair) == {"fg", "bg", "min"}, f"{where}: each pair needs fg, bg, min")
        require(pair["fg"] in names and pair["bg"] in names, f"{where}: pair uses an unknown color")
        require(pair["min"] in (3, 4.5, 7), f"{where}: min must be 3, 4.5 or 7")
        fg = next(c["hex"] for c in p["colors"] if c["name"] == pair["fg"])
        bg = next(c["hex"] for c in p["colors"] if c["name"] == pair["bg"])
        ratio = contrast(fg, bg)
        require(ratio >= pair["min"], f"{where}: {pair['fg']} on {pair['bg']} is {ratio:.2f}:1, below {pair['min']}:1")

    tags = p["tags"]
    require(set(tags) == {"hue", "tone", "mood"}, f"{where}: tags need hue, tone, mood")
    require(tags["tone"] in ("light", "mid", "dark", "both"), f"{where}: tone must be light, mid, dark or both")

    s = p["source"]
    require(set(s) <= {"creator", "url", "license", "permission", "consent_url", "attribution"}, f"{where}: unknown source fields")
    require(s.get("permission") in PERMISSIONS, f"{where}: permission must be original, license or consent")
    text(s.get("creator"), f"{where} source creator")
    if s["permission"] == "original":
        require(s["creator"] == p["author"], f"{where}: an original palette must be by its author")
    else:
        https(s.get("url"), f"{where} source url")
        text(s.get("attribution"), f"{where} attribution")
    if s["permission"] == "license":
        require(s.get("license") in OPEN_LICENSES, f"{where}: license must be one of {sorted(OPEN_LICENSES)}")
    if s["permission"] == "consent":
        https(s.get("consent_url"), f"{where} consent_url (a post or comment by the creator granting permission)")


def validate(root):
    data = json.loads((root / "palettes.json").read_text(encoding="utf-8"))
    require(set(data) == {"reviewed", "palettes"}, "palettes.json needs reviewed and palettes")
    date.fromisoformat(data["reviewed"])
    require(isinstance(data["palettes"], list) and data["palettes"], "palettes must be a nonempty list")
    seen = set()
    for p in data["palettes"]:
        palette(p, seen)
    return len(seen)


if __name__ == "__main__":
    try:
        print(f"Validated {validate(Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd())} palettes.")
    except (Invalid, ValueError, KeyError, TypeError) as e:
        sys.exit(f"Invalid: {e}")
