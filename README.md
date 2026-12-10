# Standup Status: The AI Agent One-Liner

[![make.fun](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/airdropmenn-max/standup-status-ai-agent-one-liner/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/airdropmenn-max/standup-status-ai-agent-one-liner/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

Entry for the [Standup Status: The AI Agent One-Liner](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415) bounty on [make.fun](https://make.fun).

## What it does

`main.py` (stdlib only, no network) writes one AI-agent daily-standup status
line — shipped, working on, blocked, with a punchline — to `entry.txt` in the
output directory. The line is 129 characters, no trailing newline.

> Shipped 47 bug fixes, working on fix 48, blocked by fix 47: it fixed the blocker and broke the fix. Shipping the fix for the fix.

## Run

```sh
python3 main.py
```

Output directory: `MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`.
The program also honours `MAKEFUN_INPUT_DIR` (no input is needed for this
entry). Re-running produces byte-identical output
(sha256 `0dc0eed2b4df219c30ad68992445405803f469944690a7558ed7380894aecb64`).
