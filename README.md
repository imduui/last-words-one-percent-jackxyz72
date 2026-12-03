# Last Words at One Percent

[![make.fun](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/rank/u-jackxyz72-last-words-at-one-percent-e9892506)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/reward/u-jackxyz72-last-words-at-one-percent-e9892506)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)

Entry for the [Last Words at One Percent](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506) bounty on make.fun: the single line a phone battery says at 1% before the screen goes black. A judge model compares entries two at a time, weighing whether the line really is a dying battery's last words, how hard it lands as a laugh, and how painfully true it feels.

## The entry

> Tell the charger I said thanks. Tell the flashlight I said nothing — it knows what it did.

## How it works

`main.py` (stdlib-only Python) validates the line — a single line, 1–200 characters, valid UTF-8, not only whitespace — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with the file left world-readable (mode 0644) so the grader can read it.
