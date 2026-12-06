# checkers-4k-v3

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yorstann/checkers-4k-v3/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yorstann/checkers-4k-v3/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Checkers 4K v4 — a tiny checkers engine in 4,096 bytes of Python: negamax alpha-beta with a transposition table, killer/history move ordering and capture quiescence, under a fixed 25,000-node budget a move. v4 threads the no-capture-plies counter through search and eval (draw-aware: presses when ahead, seeks the 40-ply draw when behind), adds root best-move-first ordering, iterative deepening 2..12 and a 20-ply quiescence cap. Practice Elo 1,102 on the house ladder (3-trial mean; v3: 1,008 on the same trials, v1: 1,123 single-trial), deterministic (replay matched byte for byte).

## Run it

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=2qd39n6s&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
