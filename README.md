# sc-plugins

The index of plugins for [sc-offline](https://github.com/scuba-sc/sc-offline) and any host built on the [sco-core](https://github.com/scuba-sc/sco-core) SDK.

Each plugin lives in its own repository. This repository pins one reviewed commit of each, records what it is, and will build it against the sco-core development line so a launcher can install exactly that build.

**Status: early.** The layout and the entry format are in place, with one entry (`creative`). Building, the generated index and launcher installs are not done yet; see [Roadmap](#roadmap).

## Layout

```text
plugins/<id>/entry.toml   the reviewed facts about one plugin
plugins/<id>/README.md    what it does, for players
plugins/<id>/src          the plugin's repository, as a submodule at the pinned commit
schema/entry.schema.json  the entry format
template/                 starting points for new plugins
tools/verify_entry.py     checks every entry
```

## What an entry says

```toml
id = "creative"
name = "Creative"
repository = "https://github.com/scuba-sc/sc-creative"
commit = "<full commit hash>"
path = "plugins/creative"        # plugin folder inside the repository
kind = "native"                  # native | lua | data
license = "GPL-3.0-only"         # SPDX identifier
sdk = ">=2.5"                   # oldest sco-core line it builds against
maintainers = ["scuba-sc"]
review = "first-party"           # first-party | reviewed | community-unreviewed
reviewed_commit = "<full commit hash>"
```

`commit` and `reviewed_commit` must match for an entry to be offered to players. `src` must be a submodule checked out at `commit`.

`sdk` is the oldest sco-core line the plugin builds against (`>=MAJOR.MINOR`, or `>=MAJOR.MINOR.PATCH` if it needs a particular patch). Do not add an upper bound.

## Trust

A native plugin is code that runs inside the game with the player's Windows rights. This index does not make unreviewed code safe. It makes sure players can see exactly what they are installing, that it is the reviewed commit, and that it cannot change without a new review:

- entries pin an exact commit, never a branch;
- every change to a listed plugin is a pull request with a new commit and a new review;
- `community-unreviewed` entries are never offered by a launcher.

## Adding a plugin

1. Your plugin has its own public repository, builds against sco-core, and has a `plugin.ini` and a licence.
2. Open a pull request here adding `plugins/<id>/entry.toml`, `plugins/<id>/README.md` and the `src` submodule at your commit, with `review = "community-unreviewed"`.
3. `python tools/verify_entry.py` must pass. A maintainer reviews the source at that commit and sets `review` and `reviewed_commit`.

## Roadmap

- CI builds each entry against the sco-core development line and attaches the build and its hashes to a release.
- `tools/build_index.py` writes `index.json`, which a launcher reads.
- Templates for a native C++ plugin and a data pack.
- sc-offline's own plugins move here one at a time.
