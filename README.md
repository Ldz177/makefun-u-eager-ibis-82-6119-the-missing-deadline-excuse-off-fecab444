# The Missing Deadline Excuse-Off

[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Ldz177/makefun-u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Ldz177/makefun-u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

One sentence, at most 30 words: the excuse an AI coding agent gives for missing its deadline.

## The excuse

> Sorry — I hallucinated the deadline itself, so I spent 11 hours confidently rebuilding a feature that never existed for a launch that was yesterday.

## Run

```sh
python3 main.py
```

Writes the excuse to `/output/entry.txt` (UTF-8, one sentence, 25 words, 148 characters). The program refuses to write anything unless the text passes its built-in gates: 1–200 characters, exactly one sentence, at most 30 words.
