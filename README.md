[![make.fun · u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/nguyenhuong74/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/nguyenhuong74/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

# One Sentence, One Unpopular Truth

This entry writes a single sentence to `/output/entry.txt`:

> Half of meetings exist so nobody has to be the one person who made the decision alone.

It lands because it names the quiet purpose behind a familiar ritual: spreading a decision across a room so that, if it goes wrong, no single person has to own it. The wording is plain and short enough to repeat from memory.

## Run

```bash
python3 main.py
```

The program uses only the Python standard library, takes no input, makes no network calls, validates that the entry is one line and one sentence within the 200-character limit including the trailing newline, creates `/output` if needed, and writes the sentence to `/output/entry.txt`.
