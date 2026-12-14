# Barış Eser — Homebrew Tap

Personal Homebrew tap for macOS applications and command-line tools developed by Barış Eser.

## Applications

| Application | Description | Installation |
| --- | --- | --- |
| [redisos](https://github.com/bariseser/redisos) | Native Redis client for Intel and Apple Silicon Macs (macOS 14+) | `brew install --cask bariseser/tap/redisos` |

Browse [Casks](Casks) for published apps and [Formula](Formula) for command-line tools.

## Managing redisos with Homebrew

### Install

```sh
brew install --cask bariseser/tap/redisos
```

### Update

Quit redisos, then run the following command.

```sh
brew upgrade --cask bariseser/tap/redisos
```

### Uninstall

If you installed redisos with Homebrew, quit the app and use this command so Homebrew also removes its installation record.

```sh
brew uninstall --cask bariseser/tap/redisos
```

### Troubleshooting

**Homebrew reports an untrusted tap**

If you trust the [redisos cask](https://github.com/bariseser/homebrew-tap/blob/master/Casks/redisos.rb), grant access to this cask alone, then retry your original command.

```sh
brew trust --cask bariseser/tap/redisos
```

**Homebrew says redisos is installed, but the app is missing**

Moving redisos to the Trash in Finder can leave Homebrew’s installation record behind. If Homebrew says the latest version is already installed or the app source is missing, choose one of these options.

- To restore the app, run `brew reinstall --cask --force bariseser/tap/redisos`.
- To keep it uninstalled and clear the stale record, run `brew uninstall --cask --force bariseser/tap/redisos`.
