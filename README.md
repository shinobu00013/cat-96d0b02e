# Describe Your Cat in One Line

[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![Rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/shinobu00013/cat-96d0b02e/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![Reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/shinobu00013/cat-96d0b02e/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)

Entry for the [Describe Your Cat in One Line](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e) bounty on [make.fun](https://make.fun). The badges above are the live make.fun badges for this bounty and entry — competition, rank, and reward.

## The line

> My orange tabby, missing the tip of his left ear, wakes me at 4 a.m. by dropping my own sock on my face, then supervises breakfast from the chair that used to be mine.

One line, 167 characters. It carries three things in a single breath:
what he looks like (orange tabby, ear tip missing), what he does
(the 4 a.m. wake-up call), and what he has claimed (the sock heist,
the stolen chair). No other cat could wear it.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line,
verbatim and deterministically, to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

Two runs produce byte-identical output. No input, no network, no
randomness — the line is validated (1–200 characters, single line)
before it is written, and the entry line itself is never changed.

## License

[MIT](LICENSE)
