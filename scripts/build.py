# SPDX-FileCopyrightText: Auny LLC and contributors
# SPDX-License-Identifier: MIT
"""Generate dist/ exports and swatches/ SVGs from palettes.json. Run with --check to verify they are current."""

import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from colorlib import contrast, css_oklch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def attribution(p):
    s = p["source"]
    if s["permission"] == "original":
        return f"{p['name']} by @{p['author']}, CC BY 4.0"
    return s["attribution"]


def css(data):
    out = ["/* Generated from palettes.json by scripts/build.py. Each palette keeps its own license. */", ":root {"]
    for p in data["palettes"]:
        out.append(f"  /* {attribution(p)} */")
        for c in p["colors"]:
            out.append(f"  --{p['id']}-{c['name']}: {c['hex']};")
            out.append(f"  --{p['id']}-{c['name']}-oklch: {css_oklch(c['hex'])};")
        if p["kind"] == "gradient":
            hx = {c["name"]: c["hex"] for c in p["colors"]}
            stops = ", ".join(f"{hx[s['color']]} {s['position']}%" for s in p["stops"])
            out.append(f"  --{p['id']}-gradient: linear-gradient(180deg, {stops});")
    out.append("}")
    return "\n".join(out) + "\n"


def tailwind(data):
    obj = {p["id"]: {c["name"]: c["hex"] for c in p["colors"]} for p in data["palettes"]}
    return json.dumps({"theme": {"extend": {"colors": obj}}}, indent=2) + "\n"


def design_md(data):
    out = ["# Palettes for agents", "", "Generated from palettes.json. Use only the hexes listed for a palette, by role.", ""]
    for p in data["palettes"]:
        out += [f"## {p['name']}", "", p["description"], "", f"Source: {attribution(p)}", "",
                "| Token | Hex | OKLCH | Role |", "| --- | --- | --- | --- |"]
        for c in p["colors"]:
            out.append(f"| `--{p['id']}-{c['name']}` | `{c['hex']}` | `{css_oklch(c['hex'])}` | {c['role']} |")
        if p["pairs"]:
            out += ["", "Checked pairs:", ""]
            hx = {c["name"]: c["hex"] for c in p["colors"]}
            for pr in p["pairs"]:
                out.append(f"- `{pr['fg']}` on `{pr['bg']}`: {contrast(hx[pr['fg']], hx[pr['bg']]):.2f}:1 (needs {pr['min']}:1)")
        out.append("")
    return "\n".join(out)


def swatch(p):
    cols = p["colors"]
    w, h, label = 960, 160, 44
    if p["kind"] == "gradient":
        hx = {c["name"]: c["hex"] for c in cols}
        stops = "".join(f'<stop offset="{s["position"]}%" stop-color="{hx[s["color"]]}"/>' for s in p["stops"])
        body = (f'<defs><linearGradient id="g" x1="0" x2="1" y1="0" y2="0">{stops}</linearGradient></defs>'
                f'<rect width="{w}" height="{h - label}" rx="12" fill="url(#g)"/>')
    else:
        cw = w / len(cols)
        body = "".join(f'<rect x="{i * cw:.2f}" width="{cw + 0.5:.2f}" height="{h - label}" fill="{c["hex"]}"/>'
                       for i, c in enumerate(cols))
        body = f'<clipPath id="r"><rect width="{w}" height="{h - label}" rx="12"/></clipPath><g clip-path="url(#r)">{body}</g>'
    body += f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - label - 1}" rx="12" fill="none" stroke="#000000" stroke-opacity="0.12"/>'
    title = escape(f"{p['name']}: {', '.join(c['hex'] for c in cols)}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}'
            f'<text x="2" y="{h - 14}" font-family="ui-sans-serif, system-ui, sans-serif" font-size="18" fill="#6B6B6B">'
            f'{escape(p["name"])} · {escape(attribution(p))}</text></svg>\n')


def outputs():
    data = json.loads((ROOT / "palettes.json").read_text(encoding="utf-8"))
    files = {ROOT / "dist/tokens.css": css(data), ROOT / "dist/tailwind.colors.json": tailwind(data),
             ROOT / "dist/DESIGN.md": design_md(data)}
    for p in data["palettes"]:
        files[ROOT / f"swatches/{p['id']}.svg"] = swatch(p)
    return files


if __name__ == "__main__":
    check = "--check" in sys.argv
    stale = []
    for path, content in outputs().items():
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if check and stale:
        sys.exit("Out of date, run python3 scripts/build.py: " + ", ".join(stale))
    print(("Verified " if check else "Wrote ") + f"{len(outputs())} files.")
