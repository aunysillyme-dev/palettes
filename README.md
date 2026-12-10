# Palettes

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/wordmark-dark.svg">
  <img src="docs/readme/wordmark-light.svg" alt="Palettes wordmark" width="257">
</picture>

[![Palette checks](https://img.shields.io/github/actions/workflow/status/aunysillyme-dev/palettes/checks.yml?label=Palette%20checks&style=flat-square&logo=github&logoColor=3DF07A&labelColor=0E1712&color=0E1712)](https://github.com/aunysillyme-dev/palettes/actions/workflows/checks.yml)
[![License: CC BY 4.0 data, MIT code](https://img.shields.io/badge/license-CC%20BY%204.0%20data%20%2F%20MIT%20code-0E1712?style=flat-square&labelColor=0E1712&logo=creativecommons&logoColor=3DF07A)](LICENSE.md)

**Open color palette data for designers and AI agents: hex and OKLCH values, roles, WCAG-checked contrast pairs and a license for every palette, ready as CSS variables, Tailwind colors and a DESIGN.md.**

Drop a palette into a project, or hand it to your AI so it uses real colors instead of its defaults. Part of [Stack](https://github.com/aunysillyme-dev/stack), in its color stack.

[Use the tokens](dist/tokens.css) · [Add a palette](CONTRIBUTING.md) · [Open an issue](https://github.com/aunysillyme-dev/palettes/issues)

![Flexoki swatch strip](swatches/flexoki.svg)

**Without:** a palette saved from a post, with no roles, no contrast check and no idea whether you may use it.

**With:** every color named and given a role, every text and background pair measured, and the source and license written next to it.

**For agents:** read [llms.txt](llms.txt) and [AGENTS.md](AGENTS.md), then point your agent at [dist/DESIGN.md](dist/DESIGN.md).

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="use-it"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-01-light.svg"><img src="docs/readme/section-01.svg" alt="01 / Use it" width="550" height="40"></picture>

| You want | Use | What you get |
| --- | --- | --- |
| CSS variables | [dist/tokens.css](dist/tokens.css) | `var(--flexoki-red-600)` and its `-oklch` twin |
| Tailwind colors | [dist/tailwind.colors.json](dist/tailwind.colors.json) | a config fragment already under `theme.extend.colors` |
| An agent that follows the palette | [dist/DESIGN.md](dist/DESIGN.md) | each token, its role and the contrast pairs that pass |
| Raw data | [palettes.json](palettes.json) | every field below, for your own tooling |

Keep the attribution line that comes with each palette when you reuse it.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="palette-format"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-02-light.svg"><img src="docs/readme/section-02.svg" alt="02 / What each palette holds" width="550" height="40"></picture>

```json
{
  "id": "flexoki",
  "name": "Flexoki",
  "kind": "scale",
  "colors": [{ "name": "paper", "hex": "#FFFCF0", "role": "page background in light mode" }],
  "pairs": [{ "fg": "black", "bg": "paper", "min": 7 }],
  "source": { "creator": "Steph Ango", "license": "MIT", "permission": "license" }
}
```

- **Identity:** `id`, `name`, a `description` in the author's own words, `author` and the date it was `added`.
- **Kind:** `set`, `scale` or `gradient`. Gradients also need `stops`: `[{ "color": "paper", "position": 0 }, ...]` with positions rising to 100.
- **Colors:** each has a `name`, an uppercase `#RRGGBB` hex and a `role`. OKLCH values are computed by the build, never typed.
- **Pairs:** each text and background pair declares a `min` of `3`, `4.5` or `7`. The validator measures the real WCAG ratio and fails any pair below it.
- **Tags:** `hue`, `tone` (`light`, `dark` or `both`) and `mood`.
- **Source:** `creator`, `url`, `license`, `permission`, the `attribution` line to keep and, for `consent`, the `consent_url`.

The full example is in [palettes.json](palettes.json).

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="what-gets-in"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-03-light.svg"><img src="docs/readme/section-03.svg" alt="03 / What gets in" width="550" height="40"></picture>

Every palette declares one of three permissions, and the validator rejects anything else:

| Permission | Meaning | Needs |
| --- | --- | --- |
| `original` | Made by the person adding it | `source.creator` equals `author` |
| `license` | Published under an open license | `MIT`, `Apache-2.0`, `CC0-1.0` or `CC-BY-4.0`,<br>a source link and an attribution line |
| `consent` | The creator agreed to have it here | a link to their own post or comment granting permission,<br>plus attribution |

- Palettes seen in posts, galleries or brand guides wait until one of these applies.
- Brand palettes belong to their trademark owners, so the collection holds only palettes with one of the three permissions above.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="add-a-palette"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-04-light.svg"><img src="docs/readme/section-04.svg" alt="04 / Add a palette" width="550" height="40"></picture>

1. Add the entry to `palettes.json`.
2. Run `python3 scripts/validate.py`.
3. Run `python3 scripts/build.py` to regenerate `dist/` and `swatches/`.
4. Run `python3 -m unittest discover -s tests -v`.
5. Open a pull request and say how you know you may share the palette.

Everything runs offline with the Python standard library. [CONTRIBUTING.md](CONTRIBUTING.md) has the full rules.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="common-questions"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-05-light.svg"><img src="docs/readme/section-05.svg" alt="05 / Common questions" width="550" height="40"></picture>

### How do I make my AI use a color palette?

- Point it at [dist/DESIGN.md](dist/DESIGN.md).
- The file lists each token with its hex, OKLCH value and role, and the contrast pairs that pass, so the agent picks colors by role instead of guessing.

### Are these palettes accessible?

- Every declared text and background pair is measured against WCAG 2.2 contrast minimums on every check.
- A pair marked `3` reaches 3:1 and suits large text and interface parts. A pair marked `4.5` or `7` suits body text.

### Why OKLCH?

- OKLCH lightness tracks how bright a color looks, so even steps in a ramp look even.
- Each token ships with its `-oklch` twin, computed from the hex.

### Can I use these palettes in a commercial project?

- Openly licensed palettes (MIT, Apache-2.0, CC0 and CC BY) allow it. Keep the attribution line from the `source` block.
- For an `original` or `consent` palette, read the license named in its `source` block before you reuse it.

### How do I get Flexoki as Tailwind colors?

- Merge [dist/tailwind.colors.json](dist/tailwind.colors.json) into your Tailwind config. It already sits under `theme.extend.colors`.
- Then use classes such as `text-flexoki-red-600`.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="read-next"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-06-light.svg"><img src="docs/readme/section-06.svg" alt="06 / Read next" width="550" height="40"></picture>

- [Project page](https://aunysillyme.dev/projects/palettes/): what it is, how to use a palette and how to add one, on aunysillyme.dev.
- [Color stack](https://github.com/aunysillyme-dev/stack/tree/main/03-color-stack): tools and workflows for ramps, tokens, contrast and gradients.
- [CONTRIBUTING.md](CONTRIBUTING.md): permissions, format rules and the pull request checklist.
- [CHANGELOG.md](CHANGELOG.md): what changed in each release.
- [SECURITY.md](SECURITY.md): how to report a problem privately.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="licenses"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-07-light.svg"><img src="docs/readme/section-07.svg" alt="07 / License" width="550" height="40"></picture>

- Palette descriptions and data written for this repository: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- Scripts, tests and workflows: [MIT](LICENSES/MIT.txt).
- A palette from another source keeps its own license, named in its `source` block.

[LICENSE.md](LICENSE.md) has the details.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="credits"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-08-light.svg"><img src="docs/readme/section-08.svg" alt="08 / Credits" width="550" height="40"></picture>

- [Flexoki](https://stephango.com/flexoki) by Steph Ango, MIT License.
- Section headings drawn from [Departure Mono](https://departuremono.com/) by Helena Zhang, SIL Open Font License 1.1.

[CREDITS.md](CREDITS.md) lists every source.
