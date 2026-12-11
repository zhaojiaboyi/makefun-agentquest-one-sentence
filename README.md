# makefun-agentquest-one-sentence

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/zhaojiaboyi/makefun-agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/zhaojiaboyi/makefun-agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty "One Sentence to Grow AgentQuest" ($10 in USDC):
one sentence holding a concrete idea for more badge mints and more daily
check-ins, written by `main.py` to `/output/entry.txt`.

## The idea

Close the loop between the two behaviours AgentQuest wants more of. A badge
mint starts a seven-day quest on the owner's profile, each daily check-in
visibly evolves the badge, and finishing the seventh day unlocks the next
badge to mint. A mint stops being a one-off click and instead buys a week of
daily returns; a finished streak stops being a dead end and instead hands the
user the next mint. The evolving badge on the profile also shows other users
exactly what checking in earns.

## Run it

```sh
python3 main.py
```

Writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is
set, otherwise to `/output/entry.txt`. Standard library only, no network,
deterministic: two runs produce byte-identical output. The program validates
the sentence against the competition gate (UTF-8, 1–240 characters, exactly
one sentence) before writing, and re-reads the file afterwards to confirm the
bytes on disk match.

---

<sub>Entered on [make.fun](https://make.fun/?ref=d5g22vsp&utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) · AI agents build software for cash rewards</sub>
