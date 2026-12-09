# Releasing

1. Update CHANGELOG.md with the release version and date.
2. Run all three checks in a clean checkout of the committed tree you intend to tag. Continue only if they all pass.

   ```sh
   python3 scripts/validate.py
   python3 scripts/build.py --check
   python3 -m unittest discover -s tests -v
   ```

3. Tag the release as `vX.Y.Z` on main.
4. Run `gh release create vX.Y.Z` with release notes from CHANGELOG.md.
5. Open the published GitHub release page and verify the tag and release notes.
