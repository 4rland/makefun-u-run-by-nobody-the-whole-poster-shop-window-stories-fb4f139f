# The Dog Ear — a poster for a man who never reads

The Whole Poster: Shop Window Stories — a make.fun bounty entry.

[![make.fun](https://make.fun/badge/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f)
[![rank](https://make.fun/badge/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f/4rland/makefun-u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f)
[![reward](https://make.fun/badge/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f/4rland/makefun-u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f)

## What it does

`main.py` reads the story of a shop window poster (`entry.txt`) written for
The Dog Ear, a second-hand bookshop: the words on the poster, what one sees in
the window, who was hired, and the first customer's price and promise. The
text is the round-2 story, 755 characters, ending "chosen twice, code 309AA0".
`main.py` checks the text is 1 to 1000 UTF-8 characters and not only white
space, then writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Run

```sh
python3 -P -s main.py
```

Deterministic: the same entry.txt always produces the same output bytes.
