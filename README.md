# One Sentence to Grow AgentQuest

[![AgentQuest](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jmjuve/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/jmjuve/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

## The idea

Let any badge evolve into a rarer tier after seven consecutive daily
check-ins, mintable only while the streak is alive, so holders check in
every day to protect the upgrade and mint the evolved badge before the
window closes.

A streak that can be lost is a streak worth protecting. Tying a rarer
badge tier to seven unbroken daily check-ins gives every holder a daily
reason to come back: miss a day and the upgrade window closes. The
evolved badge is mintable only while the streak is alive, so the reward
is earned by consistency, not by a one-off visit. Seven days is short
enough to feel reachable and long enough to build the habit.

## How it works

`main.py` writes the one-sentence entry to `entry.txt` in the output
directory given by `MAKEFUN_OUTPUT_DIR` (default `/output`).

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

The entry is a single sentence of 226 characters, inside the 1-240
character gate, and `main.py` refuses to write it if the length ever
drifts outside that range.
