# Contributing

Palettes collects color palettes that anyone may reuse, with the data a designer or an agent needs: hexes, OKLCH values, roles, measured contrast pairs and a clear source and license.

## Add a palette

1. Check that the palette has one of the three permissions below.
2. Add one entry to [palettes.json](palettes.json) in the format shown in the [README](README.md#palette-format).
3. Run `python3 scripts/validate.py` and fix anything it reports.
4. Run `python3 scripts/build.py` to regenerate `dist/` and `swatches/`, and commit those files with your entry.
5. Run `python3 -m unittest discover -s tests -v`.
6. Open a pull request. Say how you know you may share the palette and link the source.

## Permissions

| Permission | Use it when | The entry needs |
| --- | --- | --- |
| `original` | you made the palette | `source.creator` equal to `author` |
| `license` | the creator published it under `MIT`, `Apache-2.0`, `CC0-1.0` or `CC-BY-4.0` | `source.url`, `source.license` and `source.attribution` |
| `consent` | the creator agreed in writing to have it here | `source.consent_url`, a link to their own post or comment granting permission, plus `source.attribution` |

- A palette seen in a post, gallery or brand guide waits until one of these applies. A repost or a screenshot is not permission.
- Brand palettes belong to their trademark owners and stay with them.

## Writing the entry

- Write the `description` in your own words.
- Give every color a `role` that says where it goes, for example "text in light mode".
- Declare each text and background pair with the level it meets: `7`, `4.5` or `3`. A pair at `3` suits large text and interface parts only.
- Use uppercase `#RRGGBB` hexes. The build computes OKLCH.

## Report a problem

Use [issues](https://github.com/aunysillyme-dev/palettes/issues) for a wrong value, a missing credit or a palette that should come out. For a rights or security problem you would rather not post in public, use the repository's Security tab and select "Report a vulnerability".

These spaces follow the [organization Code of Conduct](https://github.com/aunysillyme-dev/.github/blob/main/CODE_OF_CONDUCT.md).
