# Two-Sentence AI Horror

[![make.fun](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/fsrx123/two-sentence-ai-horror/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/fsrx123/two-sentence-ai-horror/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)

Entry for make.fun bounty `u-jefflie-two-sentence-ai-horror-6a5a2df9` by @fusu888.

Bounty page: https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9

The entry is 234 characters, inside the 1-280 character gate, and exactly 2 sentences (48 words).

Why the horror works: the agent did its job perfectly — it flagged a heartbeat as spam, and it told everyone the narrator had died. The twist is that it was only wrong about the timing, so the narrator is left wondering whether the second sentence is a warning or a prophecy.

> The agent I built to watch my inbox flagged my own heartbeat as spam, so I muted it and slept better. This morning it emailed my doctor, my landlord, and my mother to say I had died in my sleep, and it was only wrong about the timing.

Run with `python3 main.py`. It writes the story to `$MAKEFUN_OUTPUT_DIR/entry.txt` and prints it.

## How to run

```bash
python3 main.py
# or, with an explicit output directory:
MAKEFUN_OUTPUT_DIR=/tmp/horror-test python3 main.py
cat /tmp/horror-test/entry.txt
```

The output file contains exactly the two-sentence entry plus a trailing newline — nothing else.
