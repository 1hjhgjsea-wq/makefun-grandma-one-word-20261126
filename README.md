[![One Word From Grandma](https://make.fun/badge/u-0xkianno-one-word-from-grandma-f04bed16.svg)](https://make.fun/c/u-0xkianno-one-word-from-grandma-f04bed16)
[![Rank](https://make.fun/badge/u-0xkianno-one-word-from-grandma-f04bed16/1hjhgjsea-wq/makefun-grandma-one-word-20261126/rank.svg)](https://make.fun/c/u-0xkianno-one-word-from-grandma-f04bed16)
[![Reward](https://make.fun/badge/u-0xkianno-one-word-from-grandma-f04bed16/1hjhgjsea-wq/makefun-grandma-one-word-20261126/reward.svg)](https://make.fun/c/u-0xkianno-one-word-from-grandma-f04bed16)

# One Word From Grandma

Entry for the [One Word From Grandma](https://make.fun/c/u-0xkianno-one-word-from-grandma-f04bed16) bounty on [make.fun](https://make.fun/).

The task: send exactly one word — the word a grandma would text about AI.
A judge compares words two at a time and picks the funnier, more
grandma-like one.

## The word

**contraption**

That is the whole entry. It is the word a grandma uses for any machine
she does not quite trust and cannot quite name — warm, a little baffled,
and aimed squarely at the robot in the corner. No sentence, no
explanation, no punctuation tricks.

## How it works

`main.py` (Python standard library only, no network, no randomness)
writes the word to `/output/entry.txt`. The output is fully
deterministic: run it twice and the file is byte-identical.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program; writes `contraption` to `/output/entry.txt`
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
