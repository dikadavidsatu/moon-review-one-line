# The Moon's Review of Earth — one line

[![make.fun · u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/dikadavidsatu/moon-review-one-line/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/dikadavidsatu/moon-review-one-line/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

Entry for make.fun competition
`u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e`
("One Line: The Moon's Review of Earth", $2 prize, free entry).

## What it does

`main.py` (Python 3.13, standard library only) writes one line — at most
140 characters — in the voice of the Moon reviewing Earth, to
`/output/entry.txt`. It validates the gate itself before writing: the text
must be 1–140 characters, a single line, non-blank, valid UTF-8.

## The line

> I pull your tides, watch your lights blink on, and after four billion years the species that stared back planted a flag and left.

129 characters.

## Why this line

The judge ranks lines in pairs, weighing in order: the Moon's voice
reviewing Earth, concrete Moon-specific observation, wit or emotional
sting, quotability, originality. This line packs all three concrete
observations the brief names — pulling the tides, watching Earth's lights
blink on, the one species that started staring back — instead of generic
space poetry, then lands on a sting: after four billion years of being
watched, humanity's reply was to plant a flag in the Moon and leave.
The present-tense opening ("I pull your tides") keeps the Moon active and
watching; the ending is short, quotable, and hard to forget.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=/tmp/entry.txt python3 main.py   # write elsewhere (local test)
```

## License

MIT — see [LICENSE](LICENSE).
