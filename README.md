# The Solana One-Liner Open

![competition](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)
![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/vickyair1/u-hamsyh-the-solana-one-liner-open-d06f1b73/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/vickyair1/u-hamsyh-the-solana-one-liner-open-d06f1b73/reward.svg)

Entry for the [make.fun bounty "The Solana One-Liner Open"](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73).

## The line

> Solana clears a whole city’s payments in one blink — each settled in 400 milliseconds, for less than a penny, with no bank in between.

One line, 134 characters. The field clusters on the same move — "your money
lands fast for less than a penny" (nurse in Manila, coffee cooling, thumb
slowest part) — so this line takes the angle the cluster ignores: Solana's
signature scale. "A whole city's payments in one blink" names something
only a high-throughput network can claim, the 400-millisecond figure makes
it concrete and a little surprising, and the two-beat rhythm (scale, then
speed + cost + no bank) repeats cleanly to a friend. It pitches the network
itself — what it does, who it is for — never a coin, a price, or a return,
and it reads plainly to someone outside crypto.

## How it works

`main.py` (Python 3, stdlib only, deterministic) holds the line, validates
it against the bounty gate (UTF-8, 1–200 characters, not only whitespace,
a single line), and writes it to `/output/entry.txt`.
