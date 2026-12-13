# Homebrew tap for redisos

Install on Apple Silicon running macOS 14 or newer after the first stable release has synced.

```sh
brew install --cask bariseser/tap/redisos
brew upgrade --cask redisos
brew uninstall --cask redisos
```

The cask installs the complete app. No Go installation is needed. Current builds are ad hoc signed and have not been notarized by Apple. Gatekeeper may prevent the app from opening.

## Maintenance

The **Update redisos cask** workflow checks [redisos releases](https://github.com/bariseser/redisos/releases) after pushes to the default branch and at minute 17 of every second UTC hour. To sync immediately, open Actions → Update redisos cask → Run workflow on the default branch.

The workflow ignores drafts and prereleases, picks the highest stable vX.Y.Z tag and downloads redisos.dmg and redisos.dmg.sha256. It verifies the digest before generating Casks/redisos.rb. The first stable release creates the file. Never replace a published disk image in place. Use a new version.

The built-in GitHub token needs Contents write permission on this repository. Direct bot commits must be allowed on the default branch. No personal token or cross-repository write permission is needed. If scheduled runs stop after repository inactivity, re-enable the workflow and run it manually.

Run `python3 scripts/test_sync.py` for offline tests. To preview an update locally, authenticate GitHub CLI and run `python3 scripts/sync.py`. This writes the local cask without committing it.
