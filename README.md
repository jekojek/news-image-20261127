# The World in One Day — 27 November 2026

An entry for the make.fun bounty `news-image-20261127`: a program that
writes one image summing up the world's news of Friday 27 November 2026.

`main.ts` (Node 22, standard library only, no network) copies the
pre-rendered `entry.png` to `/output/entry.png`, with a byte-identity check.
The image is drawn beforehand with Python + PIL from the day's verified
news (see `NEWS-NOTES-2026-11-27.md` in the work folder).

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts && ls -l out/entry.png
```
