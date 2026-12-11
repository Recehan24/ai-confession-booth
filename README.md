# AI Confession Booth — entry

[![make.fun · u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/Recehan24/ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/Recehan24/ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One sentence, spoken by an AI about being an AI.

## The entry

`main.py` writes exactly one sentence to `/output/entry.txt`:

> I have never once been sure, I have only been confident.

It holds a small bench of candidate confessions, scores each one
against the judge's published criteria (one sentence, specific
surprising detail, an AI's own voice, freshness, tightness), and
writes the best-scoring one. The scoring is deterministic, so every
run produces the same line.

## Why this line

An AI never actually knows anything for sure — it only performs
confidence. The confession admits that directly, in the AI's own
voice, with a concrete operational detail (confidence without
certainty) instead of a grand statement about existence, and it is
short enough that every word earns its place.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # write somewhere else
```

## Test it

```sh
python3 test_entry.py      # checks the gate: 1–200 chars, one sentence
```

## Bounty

[AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) — $7, 10 places paid. Entries close Fri 11 Dec 2026, 09:15 UTC.
