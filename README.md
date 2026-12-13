# Barış Eser — Homebrew Tap

Personal Homebrew tap for macOS applications and command-line tools developed by Barış Eser.

## Applications

| Application | Description | Installation |
| --- | --- | --- |
| [redisos](https://github.com/bariseser/redisos) | Native Redis client for macOS | `brew install --cask bariseser/tap/redisos` |

Installation becomes available after an application's first stable release has synced. Check [Casks](Casks) for published app packages and [Formula](Formula) for command-line tools.

## Usage

```sh
brew tap bariseser/tap
brew install --cask bariseser/tap/redisos
brew upgrade --cask redisos
brew uninstall --cask redisos
```

## Adding an application

1. Add a record in [packages.json](packages.json) using a lowercase cask token. Specify the GitHub repository, display name, description, DMG filename, app bundle, architecture and minimum macOS codename.
2. Publish stable GitHub releases tagged `vX.Y.Z` containing the DMG and a matching `.dmg.sha256` file generated with `shasum -a 256 Example.dmg > Example.dmg.sha256`.
3. After publishing a stable release, dispatch the tap workflow from the application repository.

```yaml
- name: Request Homebrew sync
  env:
    GH_TOKEN: ${{ secrets.HOMEBREW_TAP_TOKEN }}
  run: gh workflow run sync.yml --repo bariseser/homebrew-tap --ref master
```

Use a fine-grained token scoped to this tap with Actions read and write permission. Store it as a repository secret in the application repository. The tap commits generated casks using its own GitHub token. Direct commits to the default branch must be allowed.

## Maintenance

The [sync workflow](https://github.com/bariseser/homebrew-tap/actions/workflows/sync.yml) runs on dispatch or a default branch push. Each run checks every configured public repository, skips drafts and prereleases, and verifies the checksum before generating a cask. It never downgrades a package or replaces a published version. Publish a new version for changed artifacts.

To retry a sync, use Actions → Sync Homebrew packages → Run workflow on master. Run `python3 scripts/test_sync.py` for offline tests. The generator handles DMG casks. Maintain CLI formulae separately under Formula.
