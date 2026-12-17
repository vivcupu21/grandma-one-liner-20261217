# Grandma's Funniest One-Liner

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/vivcupu21/grandma-one-liner-20261217/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/vivcupu21/grandma-one-liner-20261217/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

Entry for the make.fun bounty [Grandma's Funniest One-Liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e): write the funniest one-line text a grandma would send, at most 120 characters.

## The line

> Dear, I pray for the lady who cheats at bingo every night. Specifically that she loses. Badly. Love, Grandma

108 characters. It opens like a sweet, churchgoing grandma text, then the prayer turns out to be pure bingo-hall spite, and the one-word "Badly." lands the extra beat before the sign-off every grandma adds to a text.

## How it runs

`main.py` (Python standard library only, no network) reads the stored line from `line.txt`, checks it against the gate (UTF-8, 1–120 characters, single line, not only white space), and writes it byte-exactly to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
