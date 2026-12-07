# sc-plugins

The index of plugins for [sc-offline](https://github.com/scuba-sc/sc-offline) and any host built on the [sco-core](https://github.com/scuba-sc/sco-core) SDK.

Each plugin lives in its own repository. This index records one reviewed source commit per plugin and the minimum sco-core line needed to build it. Building from Core source and making those exact builds available through a launcher are planned.

**Status: early.** The layout and the entry format are in place, with one entry (`creative`). Building, the generated index and launcher installs are not done yet; see [Roadmap](#roadmap).

**SDK status:** This index follows the Core SDK **2.5.0** development line (`2.5.0-dev.1`).
Core's `sdk-v2.5.0-rc.1` candidate target is not published. `sdk-v2.4.0` is the latest published
SDK and `sdk-v2.4.1-rc.1` is a pre-release; neither is downloaded to validate the index.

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

`sdk` is the minimum Core source line the plugin can build against (`>=MAJOR.MINOR`, or
`>=MAJOR.MINOR.PATCH` if it needs a particular patch). For example, `>=2.5` admits 2.5 and
newer lines; it does not select a release archive or require an exact SDK tag. Do not add an
upper bound. The entry checker validates the metadata; it does not build the plugin or qualify
its runtime compatibility.

### Target an older plugin API minor

The catalogue's `sdk` field is separate from the plugin API in `plugin.ini`. A plugin can use
SDK 2.5 source and still target an older API 1.x host. Scaffold it with the SDK's
`sco-new-plugin.py --target-api 1.0` (with the normal plugin arguments), or set
`SCO_PLUGIN_TARGET_API_MINOR` to `0` before expanding `SCO_PLUGIN` in C++. For hand-written
plugins, make `api = 1.0` in `plugin.ini` agree with the native declaration, when present.
Use table-size checks for optional newer members, and test on the oldest host you claim to
support. Lowering the declared minor does not make a newer required service or capability available.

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
