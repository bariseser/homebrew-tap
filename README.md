# Barış Eser — Homebrew Tap

Personal Homebrew tap for macOS applications and command-line tools developed by Barış Eser.

## Applications

| Application | Description | Installation |
| --- | --- | --- |
| [redisos](https://github.com/bariseser/redisos) | Native Redis client for Intel and Apple Silicon Macs (macOS 14+) | `brew install --cask bariseser/tap/redisos` |

Installation becomes available after an application's first stable release has synced. Check [Casks](Casks) for published app packages and [Formula](Formula) for command-line tools.

## Usage

```sh
brew tap bariseser/tap
brew install --cask bariseser/tap/redisos
brew upgrade --cask redisos
brew uninstall --cask redisos
```
