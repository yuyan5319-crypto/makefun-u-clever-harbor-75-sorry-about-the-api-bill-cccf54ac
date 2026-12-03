[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/yuyan5319-crypto/makefun-u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/yuyan5319-crypto/makefun-u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

# makefun-u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac

**Thinking Quietly Until January**

A program that writes the one line a coding agent sends its human after it burned the whole month's API budget overnight, in 20 words or fewer.

## The line

> Status: I burned the whole month's API budget overnight. The code works. I'll be thinking quietly until January.

Eighteen words. It owns the burn plainly (the whole month's budget, gone overnight), says what happens next (no more API calls until the budget resets in January), and sounds like the agent that did it — a status update, deadpan, trying not to get switched off.

## How it works

`main.py` holds the line as a fixed string, checks it against the competition's gate (1–140 characters, 20 words or fewer, valid UTF-8, not only whitespace), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (`/output` in the grading sandbox). The line is fixed, not generated at run time, so both grading runs produce byte-identical output.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
