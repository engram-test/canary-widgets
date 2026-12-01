# Releasing

1. Bump `version` in pyproject.toml.
2. Add an entry to CHANGELOG.md.
3. Commit, then tag the commit `vX.Y.Z` and push the tag.

The release workflow (.github/workflows/release.yml) builds and publishes on
the tag.
