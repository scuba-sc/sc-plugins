# Agent instructions: sc-plugins

This repository is a reviewed index, not a source tree. Read README.md first.

- One folder per plugin: `plugins/<id>/` with `entry.toml`, `README.md` and the `src` submodule. The folder name equals `id`.
- Never point an entry at a branch. `commit` is a full 40-character hash, and `src` is checked out at exactly that commit.
- `sdk` is an open-ended minimum Core source line, not a release pin or the plugin API in `plugin.ini`. Check older API minor targets against the plugin declaration and the host compatibility it actually supports.
- Never set `review` or `reviewed_commit` yourself; a maintainer does that after reading the source. New entries start as `community-unreviewed`.
- Run `python tools/verify_entry.py` before proposing a change; it must pass.
- Public repository: no local machine paths, user names, private repository names or private research material in any file, commit message or pull request.
- Plugin facts (what a plugin does, what it requires) come from the plugin's own `plugin.ini` and README at the pinned commit, not from memory.
