# Working on Palettes

Read [CONTRIBUTING.md](CONTRIBUTING.md) before editing. It defines what may be added, the permission each palette needs and the format.

- `palettes.json` is the only file you edit by hand for palette data. Everything in `dist/` and `swatches/` is generated from it.
- After any change to `palettes.json`, run `python3 scripts/build.py` and commit the regenerated files with it.
- Run `python3 scripts/validate.py`, `python3 scripts/build.py --check` and `python3 -m unittest discover -s tests -v`. All three work offline with the Python standard library.
- Hex values are uppercase `#RRGGBB`. OKLCH values are computed by the build, never typed.
- A pair's `min` (`3`, `4.5` or `7`) is the WCAG level it promises. The validator measures every pair and fails one that falls short.
- Add a palette only with one of the three permissions in CONTRIBUTING.md. Brand palettes belong to their trademark owners and stay with them.
- Keep each palette's `source.attribution` line exactly as its license asks.
- Commit messages and PR text describe the change only. No internal tracker ids.
- README section headings are images with a text `alt` and an anchor above each; keep both when editing a section.
