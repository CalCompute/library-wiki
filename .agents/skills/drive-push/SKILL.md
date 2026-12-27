---
name: drive-push
description: 'Upload new rehosted originals to the public "CalCompute Library" Drive, rewrite its contents Docs, and refresh the site''s Drive listing. Use only when the maintainer pushes to GitHub, never at ingest.'
---

# Drive push

The rules in [AGENTS.md](../../../AGENTS.md) apply to every step.

Run `python3 bin/drive_push.py --check`, then `python3 bin/drive_push.py`. It uploads new rehosted originals, rewrites its Docs (the guide, whose tabs list every source with its web address, one Doc for each element in the folder 0 - SOURCES BY ELEMENT, and the legislative contents), and rewrites `raw/drive/.listing.json` and `raw/drive/.folders.json`. Commit those two files. If it prints `NOT PUSHED`, fix the source page the line comes from and run it again.
