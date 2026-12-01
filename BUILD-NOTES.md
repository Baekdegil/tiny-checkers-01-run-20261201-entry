# Tiny Checkers v1 — build notes

## Design
- `main.py` (3,755 bytes, stdlib only): board as a 32-int list,
  precomputed step/jump neighbour tables, DFS multi-jump gen with
  crowning-ends-the-move, negamax alpha-beta + capture quiescence,
  transposition table, capture-first ordering with killer/history,
  iterative deepening to a fixed 12,000-node budget per move.
  Eval: man 100 + 7/advancement rank, king 180, scaled up as
  pieces come off. Deterministic: no clock, no RNG.
- One real bug found locally and fixed: a node-budget abort unwinds
  past the un-apply calls, leaving the board mutated. `root` now
  saves the board and restores it on abort.

## Local verification
- Move gen: start position 7 black moves; single jump, double jump
  (c3-e5-c7), apply/unapply round-trip all verified.
- Speed: ~47k nodes/s opening (12k nodes in ~0.25 s), ~125k/s in
  sparse positions. Board unchanged after every root call (asserted
  over 8 self-play plies).

## Grade-local, practice trial-0 (--driver process)
- Commit 690c947, Python 3.13.18 standalone (no docker on this box).
- Elo 1047: 3W 13D 8L over 24 games, spare plies 937. Ran 154.8 s,
  exit 0, no protocol errors, no crashes.
- Even vs level 4 (depth-6, 1087), wins at games 4/6/19; 0 wins vs
  level 5 (depth-8, 1235); 2 draws vs level 6 (nodes-32k). Most
  draws by the 40-ply no-capture rule; losses by no_moves.
- Clock: our thinking 149,267 ms of 360,000 ms over 1,216 moves
  (mean 123 ms, max 397 ms) — ~211 s unused.

## v2 ideas
- Raise node budget to ~20,000 (est. ~250 s of clock).
- King piece-square terms, back-rank bonus; tune king value (180
  vs the house's 130). Add king centralisation/mobility: several
  no_moves losses came from drifting into blocked endgames.
