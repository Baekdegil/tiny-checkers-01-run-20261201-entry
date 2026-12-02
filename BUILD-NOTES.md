# Tiny Checkers — build notes

## v1 (commit 7d7de52, submitted 2026-12-01)
- `main.py` (3,755 B, stdlib only): 32-int board, precomputed
  step/jump tables, DFS multi-jump gen (crowning ends the move),
  negamax alpha-beta + capture quiescence, transposition table,
  capture-first ordering with killer/history, iterative deepening
  to a fixed 12,000-node budget/move. Eval: man 100 + 7/rank,
  king 180, scaled up as pieces come off. No clock, no RNG.
- Bug fixed: node-budget abort unwound past un-apply calls,
  mutating the board; `root` saves/restores the board on abort.
- Grade-local trial-0: Elo 1047, 3W/13D/8L, 937 spare plies,
  154.8 s. Even vs depth-6 (1087); 0 wins vs depth-8 (1235).
  Most draws by 40-ply no-capture; losses by no_moves.

## v2
- Node budget 12,000 -> 20,000 first: Elo 1006, 2W/13D/9L, and
  game 24 lost on time — 360 s clock exhausted. 20k too big.
- Retried at 15,000: Elo 1068, 6W/13D/5L, 1,920 spare plies,
  258.8 s wall, no time loss. Best local result so far.
- Eval: king 180 -> 200; centrality c = 14-|2f-7|-|2r-7|:
  men +c, kings +2c.
- Smoke tests: 7 start moves, jump gen, apply/unapply
  round-trip, board intact after root, centre king ev 304
  vs corner 271.
- Still below the ~1330 paid bar (leader 1480). Leaks: losses
  by no_moves (blocked endgames); most draws by no-capture.
- Local grading used a python3.13 -> python3.12 shim in ~/bin
  (no 3.13 installed, no docker). Practice trials redraw the
  house seed each run, so ~20 Elo deltas carry noise.
