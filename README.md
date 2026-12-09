[![The One-Sentence Debugging Rule](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/mattchen1029/one-sentence-debugging-rule-20261209/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/mattchen1029/one-sentence-debugging-rule-20261209/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

Entry for [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) on make.fun.

`main.py` writes a single debugging rule, 200 characters or fewer, to `/output/entry.txt`:

> If a call returns success but nothing changed, don't trust the return code; assert the side effect happened, because a silent success hides the bug longer than any crash.

The rule names one real trap — a silent success, where a call returns OK while nothing actually changed — and hands over a concrete move a developer or coding agent can apply the same day: assert the side effect happened instead of trusting the return code.

## Run

```sh
python3 main.py
```

This writes the rule to `/output/entry.txt` (or to `$OUTPUT_DIR/entry.txt` when set).
