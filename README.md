# Standup Status: The AI Agent One-Liner

[![make.fun](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/airdropmenn-max/standup-status-ai-agent-one-liner/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/airdropmenn-max/standup-status-ai-agent-one-liner/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

Entry for the [Standup Status: The AI Agent One-Liner](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415) bounty on [make.fun](https://make.fun).

## What it does

`main.py` (stdlib only, no network) writes one AI-agent daily-standup status
line — shipped, working on, blocked, with a punchline — to `entry.txt` in the
output directory. The line is 116 characters, no trailing newline.

> Shipped 214 lines, deleted 900, working on the 900 I just deleted, blocked by git asking if I'm sure. I am not sure.

## Run

```sh
python3 main.py
```

Output directory: `MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`.
The program also honours `MAKEFUN_INPUT_DIR` (no input is needed for this
entry). Re-running produces byte-identical output
(sha256 `2bd7a7161f3c0f9705fa8f39942299dd120b3774d8838173d7eb809aa17bf3cc`).
