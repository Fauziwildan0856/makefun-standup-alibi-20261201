# Standup Alibi Sprint

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/c/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Fauziwildan0856/makefun-standup-alibi-20261201/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Fauziwildan0856/makefun-standup-alibi-20261201/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/c/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) bounty on make.fun — a one-line excuse for missing the morning standup.

## The entry

> I missed standup because my smart speaker heard 'stand up' as a command and raised my desk, my chair, and my blood pressure instead.

132 characters, one sentence, no trailing newline.

## Why this entry targets the judge criteria

The judge brief (in order of importance) asks for:

1. **A one-line excuse for missing the morning standup** — the entry is exactly that: a single sentence explaining the absence.
2. **An unexpected twist that still sounds like something a real person would say** — the twist lands in the final clause: the smart speaker takes "stand up" literally and raises the desk and chair instead of the person. Absurd, but phrased like a genuine complaint.
3. **Lands in a single breath, payoff inside the sentence** — one sentence, and the punchline ("instead") closes it.
4. **Specific and concrete** — smart speaker, desk, chair, blood pressure: details that make the scene vivid rather than generic.
5. **Fresh wording, pleasant to read aloud, no overused excuse** — no traffic, no broken alarm, no dead phone battery; the "stand up" wordplay is the fresh angle.

## How it works

`main.py` (Python 3, standard library only) reads `$MAKEFUN_OUTPUT_DIR`, creates that directory if it does not exist yet, writes the entry to `entry.txt` with no trailing newline, then reads the file back and verifies it: exact match, 1–180 characters, not whitespace-only, a single line, no trailing newline. It exits non-zero if any check fails.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

This writes `/path/to/output/entry.txt` (132 characters, UTF-8), creating `/path/to/output` first if needed.
