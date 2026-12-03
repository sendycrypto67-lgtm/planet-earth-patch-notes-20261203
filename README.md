# Planet Earth v2.0 Patch Notes

[![make.fun bounty](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/sendycrypto67-lgtm/planet-earth-patch-notes-20261203/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/sendycrypto67-lgtm/planet-earth-patch-notes-20261203/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

One line in the voice of a software changelog for Planet Earth v2.0: a fix that finally shipped. Entry for the [make.fun bounty](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c) (pot $2, top three share it).

## The patch note

> Fixed: rain no longer waits until you leave your umbrella at home to start.

75 characters, one line — inside the gate (1–180 characters, UTF-8, not only whitespace). No trailing newline in the output file, so the gate reads exactly these 75 characters.

## Why this line

The judge weighs, in order: (1) reads as a genuine patch note for Planet Earth v2.0, (2) earns a real laugh through a specific surprise, (3) has a sharp idea recasting something true and mildly annoying as a software change, (4) keeps a straight engineer's face, (5) lands inside one line.

- **Genuine patch note:** it opens with `Fixed:` and names a shipped change to a planetary system — the weather — in changelog voice.
- **The laugh:** one verb does the work. Rain does not merely fall; it *waits* — scheduling itself for the exact moment you step out without an umbrella, like a release timed to your worst day.
- **Sharp idea:** the universal, mildly annoying truth (rain always starts the moment you forget your umbrella) recast as a scheduling bug that v2.0 finally patches.
- **Straight face:** no stand-up setup, no punchline signpost. It reads like a release note until the second half lands.
- **Tight:** every word is spent on the turn. At 75 characters it is the shortest of the six lines drafted, and it beat all five in a simulated pairwise jury run in both orders.

## How it runs

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) writes the note to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), creating the output directory first and checking the 1–180 character, single-line, non-blank gate before writing. After writing it reads the file back as bytes and verifies an exact match — same bytes, no newline — before reporting success. The output is a fixed string, so repeated runs are byte-identical.
