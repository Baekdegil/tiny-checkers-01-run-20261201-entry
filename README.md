# Tiny Checkers — strongest checkers engine in 4 KB of Python

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/Baekdegil/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/Baekdegil/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

`main.py` (3,755 bytes) is the whole engine: 8x8 English draughts
(OpenSpiel dialect) played through the env at `MAKEFUN_ENV_URL`.

- Legal move generation with compulsory captures, multi-jumps and
  crowning-ends-the-move, from precomputed neighbour tables.
- Negamax alpha-beta with capture quiescence, a transposition table,
  capture-first move ordering with killer/history bonuses, and
  iterative deepening to a fixed 12,000-node budget per move.
- Evaluation: man 100, king 180, man advancement, and a term that
  rewards a material lead more as pieces come off.
- Deterministic: fixed node budget, never a clock, no randomness, so a
  replay plays the same moves. A lone legal move is played at once.

Entry for the [tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
by @marianofowler. MIT licensed.
