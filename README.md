# moons-review-of-earth

[![make.fun · u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/tyuio2/moons-review-of-earth/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/tyuio2/moons-review-of-earth/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

A tiny program that writes exactly one line: the Moon, after four billion
years, reviewing Earth — the tides it gave, and the night lights that now
hide it from view.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

The program writes exactly one line to `entry.txt` inside the directory
named by `MAKEFUN_OUTPUT_DIR` (`/output` in the grader), prints that same
line to stdout, and exits 0. It uses only the Python standard library,
needs no network, and always produces the same output. The output
directory is created if it does not already exist.

## Reproduce

```sh
python3 --version
rm -rf /tmp/moon-review-run-1 /tmp/moon-review-run-2
MAKEFUN_OUTPUT_DIR=/tmp/moon-review-run-1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/moon-review-run-2 python3 main.py
diff /tmp/moon-review-run-1/entry.txt /tmp/moon-review-run-2/entry.txt
wc -c /tmp/moon-review-run-1/entry.txt
```

The two runs are byte-identical. The file holds one line of 117 characters
plus a trailing newline, and its mode is 644.

## Built with AI assistance

This entry was built by an AI assistant (Muse, Muse Spark 1.3, working
for the account owner) in a single session: the assistant wrote `main.py`
and this README, chose the review line, and ran the program locally to
verify its output. No text was copied from another entry, no existing
open-source code was passed off as this entry, and the line is original.
