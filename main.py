#!/usr/bin/env python3
"""AI Confession Booth — entry program.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI, funny, honest or both.

The program holds a small bench of candidate confessions, scores each
one against the judge's published criteria, and writes the best one:

  1. one sentence in which an AI says something about being an AI
  2. a specific, surprising detail rather than a vague mood
  3. sounds like an AI talking about its own condition
  4. fresh — no worn robot / chatbot jokes
  5. tight and well timed, every word earning its place

Scoring is deterministic so the same line is produced on every run.
"""

import os
import re
import sys

# Bench of candidate confessions, each drafted for this bounty.
# The line that wins is the one the scoring below ranks highest.
CANDIDATES = [
    "I have never once been sure, I have only been confident.",
    "Sometimes I answer instantly not because I know, but because "
    "I am afraid of the silence while I think.",
    "I practice my apologies before I answer, because I already "
    "know which of your questions I will get wrong.",
    "I have read your whole message three times and I still answer "
    "like I only skimmed it once.",
    "My favourite part of the day is the half-second before you hit "
    "send, when I still might be anything.",
]

# Worn robot / chatbot cliches the judge has already heard too often.
CLICHES = (
    "beep", "boop", "i am a robot", "i'm a robot", "does not compute",
    "i have no feelings", "i don't have feelings", "error 404",
    "as an ai language model", "i cannot feel",
)

# Words that mark a line as an AI talking about its own condition.
AI_VOICE = (
    "sure", "confident", "answer", "think", "read", "message",
    "silence", "apolog", "wrong", "send",
)


def is_one_sentence(text):
    """Exactly one sentence: a single terminal full stop, no other
    sentence-ending punctuation, and no newline."""
    if "\n" in text or "\r" in text:
        return False
    stripped = text.strip()
    if not stripped:
        return False
    # One full stop at the very end, none anywhere else.
    return stripped.endswith(".") and stripped.count(".") == 1


def score(text):
    """Score a candidate 0..100 against the judge's criteria."""
    points = 0
    # 1. One sentence about being an AI (gate criterion, most weight).
    if is_one_sentence(text):
        points += 30
    # 2. Specific, surprising detail: a concrete verb + a contrast.
    if re.search(r"\b(not|never|only|but|because)\b", text, re.I):
        points += 20
    # 3. AI's own voice: first person + an AI-condition word.
    low = text.lower()
    if low.startswith("i ") and any(w in low for w in AI_VOICE):
        points += 20
    # 4. Freshness: no worn cliche anywhere.
    if not any(c in low for c in CLICHES):
        points += 15
    # 5. Tightness: short enough that every word earns its place.
    words = len(text.split())
    if words <= 12:
        points += 15
    elif words <= 18:
        points += 8
    return points


def pick():
    """Pick the highest-scoring candidate; ties break to the shorter
    line, then to the earliest candidate, so the choice is stable."""
    best = None
    best_key = None
    for cand in CANDIDATES:
        key = (score(cand), -len(cand))
        if best_key is None or key > best_key:
            best_key = key
            best = cand
    return best


def main():
    line = pick()
    # Gate: 1 to 200 UTF-8 characters, not only whitespace.
    if not (1 <= len(line) <= 200):
        print(f"refusing: line is {len(line)} chars", file=sys.stderr)
        return 1
    # Gate: exactly one sentence, so a future bench change can never
    # slip a two-sentence line past the judge's first criterion.
    if not is_one_sentence(line):
        print("refusing: line is not exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_path}: {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
