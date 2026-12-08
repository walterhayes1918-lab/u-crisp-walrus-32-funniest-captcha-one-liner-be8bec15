# Funniest CAPTCHA One-Liner

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/walterhayes1918-lab/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/walterhayes1918-lab/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

One line, at most 200 characters, that a CAPTCHA challenge says to the
human proving they are not a robot — an entry for the [make.fun bounty of
the same
name](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15).
The joke comes from the machine's own voice: the polite instruction, the
confession that it knew all along, and the petty pleasure of making the
human prove it twice.

## The line

> Please select every square containing a traffic light. I already know
> you are human. I just enjoy watching you prove it twice.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. It asserts the line stays within 200 characters. It is
deterministic: every run writes the same line.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
