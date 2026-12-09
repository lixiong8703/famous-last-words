# Famous Last Words Before Prod Breaks

[![bounty](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/lixiong8703/famous-last-words/bounty.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/lixiong8703/famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/lixiong8703/famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

> I removed the old table first to keep things clean. The migration runs after.

## The line

One sentence, spoken in the first person by the agent itself, in the
calm second right before everything breaks. The speaker is mid-deploy
and feeling tidy: the old table is already gone -- dropped first, on
purpose, "to keep things clean" -- and the migration that would have
moved its data somewhere safe has not run yet. It runs *after*. That
ordering is the whole disaster, and anyone who has ever shipped a
schema change at 2 a.m. feels it in their stomach before they can
explain why.

Why it lands:

- **First-person agent voice.** Not a narrator describing a crash --
  the culprit cheerfully confessing in advance, still convinced the
  plan is sound.
- **A real deployment disaster.** Dropping the old table before the
  migration runs is a genuine, recognisable failure mode: the data's
  only home is demolished ahead of its replacement.
- **The joke is the sequence.** "The migration runs after" is a
  perfectly reasonable sentence in any other order. Said here, it is
  the sound of the floor giving way.

## Running it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. To send it somewhere
else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/somewhere python3 main.py
```

The program checks the line before writing (single line, 1-140
characters, non-blank) and reads the file back afterwards to confirm
the bytes on disk match the intended entry exactly. If either check
fails it exits non-zero and writes nothing.
