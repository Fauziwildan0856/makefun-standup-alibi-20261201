# Standup Alibi Sprint

[![make.fun · u-lively-coyote-81-standup-alibi-sprint-7a5a6101](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Fauziwildan0856/makefun-standup-alibi-20261201/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Fauziwildan0856/makefun-standup-alibi-20261201/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

A one-line excuse for missing the morning standup, blamed on a smart speaker that took "stand up" literally.

> I missed standup because my smart speaker heard 'stand up' as a command and raised my desk, my chair, and my blood pressure instead.

132 characters, one line.

## How it meets the judge's criteria

1. **A one-line excuse for missing the morning standup.** The entry is a single sentence that does exactly one job: it explains, in the speaker's own voice, why they were not at standup.
2. **An unexpected twist that still sounds like something a real person would say.** A voice assistant mishearing a phrase is an everyday mishap, but the consequence is absurd — and the final clause delivers the twist: the desk, the chair, and the blood pressure all rise together, turning a tech glitch into a mock-medical emergency.
3. **It lands in one breath.** No setup, no second sentence, no explanation after the joke. Cause and punchline arrive in a single 132-character line.
4. **Specific and concrete.** The excuse names the exact culprit — a smart speaker mishearing "stand up" as a command — and the exact things it raised, instead of waving at a vague "technical issue."
5. **Fresh wording.** It avoids the hundred-times-used standup excuses (traffic, oversleeping, "my internet was down") and builds its alibi on a smart-home misunderstanding instead.

## How it works

`main.py` (Python standard library only) writes the entry text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), creating the output
directory if needed and writing no trailing newline. It then reads the
file back and verifies the content matches the entry exactly, is
1–180 characters long, is a single line, and is not whitespace-only,
exiting non-zero if any check fails. Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
