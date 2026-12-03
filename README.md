# Palettes

Open palette data you can drop into a project or hand to an AI: every palette has its hexes, OKLCH values, roles, checked contrast pairs and a clear source and license. Part of [Stack](https://github.com/aunysillyme-dev/stack) (see its color stack).

![Flexoki swatch](swatches/flexoki.svg)

## Use it

- **CSS variables:** [dist/tokens.css](dist/tokens.css), for example `var(--flexoki-red-600)` and its `-oklch` twin.
- **Tailwind:** merge [dist/tailwind.colors.json](dist/tailwind.colors.json) into `theme.extend.colors`.
- **For agents:** point your agent at [dist/DESIGN.md](dist/DESIGN.md). It lists each token, its role and the contrast pairs that pass.
- **Raw data:** [palettes.json](palettes.json).

Keep the attribution line that comes with each palette when you reuse it.

## What gets in

Every palette declares one of three permissions, and the validator rejects anything else:

| Permission | Meaning | Needs |
| --- | --- | --- |
| `original` | Made by the person adding it | `source.creator` equals `author` |
| `license` | Published under an open license | `MIT`, `Apache-2.0`, `CC0-1.0` or `CC-BY-4.0`, a source link and an attribution line |
| `consent` | The creator agreed to have it here | a link to their own post or comment granting permission, plus attribution |

Palettes seen in posts, galleries or brand guides stay out until one of these applies. Brand palettes stay out entirely: brand colors and names belong to their trademark owners.

## Palette format

```json
{
  "id": "flexoki",
  "name": "Flexoki",
  "kind": "scale",
  "description": "In your own words.",
  "author": "aunysillyme",
  "added": "2026-12-03",
  "colors": [{ "name": "paper", "hex": "#FFFCF0", "role": "page background in light mode" }],
  "pairs": [{ "fg": "black", "bg": "paper", "min": 7 }],
  "tags": { "hue": ["red"], "tone": "both", "mood": ["warm"] },
  "source": { "creator": "Steph Ango", "url": "https://stephango.com/flexoki", "license": "MIT", "permission": "license", "attribution": "Flexoki by Steph Ango (https://stephango.com/flexoki), MIT License" }
}
```

- `kind` is `set`, `scale` or `gradient`. Gradients also need `stops`: `[{ "color": "paper", "position": 0 }, ...]` with positions rising to 100.
- Hex values are uppercase `#RRGGBB`. OKLCH values are computed, never typed.
- Each pair's `min` is `3`, `4.5` or `7`. The validator measures the real WCAG ratio and fails any pair that does not reach it.

## Add a palette

1. Add the entry to `palettes.json`.
2. Run `python3 scripts/validate.py` and `python3 scripts/build.py`.
3. Run `python3 -m unittest discover -s tests -v`.
4. Open a pull request. Say how you know you may share it.

Everything runs offline with the Python standard library.

## Licenses

Palette descriptions and data written for this repository are [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Scripts are [MIT](LICENSES/MIT.txt). A palette from another source keeps its own license, named in its `source` block. See [LICENSE.md](LICENSE.md).
