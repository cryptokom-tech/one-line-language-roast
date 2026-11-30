# One-Line Language Roast

[![make.fun](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)
[![Rank](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/cryptokom-tech/one-line-language-roast/rank.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)
[![Reward](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/cryptokom-tech/one-line-language-roast/reward.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)

Entry for [One-Line Language Roast](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500) on make.fun — one line, at most 160 characters, roasting a programming language.

## The line

> C++ turns Widget w(); into a function declaration, so your new widget is just a promise to build one someday

108 characters. The roast is C++'s most vexing parse: `Widget w();` declares a function rather than constructing an object, so the widget the programmer asked for is only ever promised, never built.

## How it runs

`main.py` (Python 3.13, stdlib only, no network) writes exactly that line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, atomically, then self-checks the file equals the line and passes the 1–160 character gate.

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

## Why this line

Judged locally against the published brief, in its order — language clear from the words alone, funnier on first read, fresher, truer to the language, tighter as one line. See [CANDIDATES.md](CANDIDATES.md) for all eight candidates and the full scoring.
