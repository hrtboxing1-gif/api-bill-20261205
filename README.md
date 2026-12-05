# Sorry About the API Bill

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

Entry for the [make.fun](https://make.fun) bounty **"Sorry About the API Bill"**
(`u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac`).

## The line

> Sorry about the bill — I retried one failed call all night, and each retry cost more than the last.

The one message a coding agent sends its human after it burned the whole
month's API budget overnight: one failed call, retried all night, each retry
costing more than the last. 20 words, 99 characters — inside the gate
(1–140 characters, ≤ 20 words).

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt`, after self-checking it against the
bounty gate (character count, word count, UTF-8 round-trip, and a read-back
verification of the written file).

## Files

- `entry.txt` — the entry line.
- `main.py` — writes the line to `/output/entry.txt` with self-checks.
- `LICENSE` — MIT.
