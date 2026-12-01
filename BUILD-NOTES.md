# Tiny Checkers v1 — build notes

## Design
- `main.py` (3,755 bytes, Python 3.13 stdlib only): board as a 32-int
  list, precomputed step/jump neighbour tables, DFS multi-jump
  generation with crowning-ends-the-move, negamax alpha-beta +
  capture quiescence, transposition table, capture-first ordering
  with killer/history, iterative deepening to a fixed 12,000-node
  budget per move. Eval: man 100 + 7/advancement rank, king 180,
  scaled up as pieces come off. Deterministic (no clock, no RNG).
- One real bug found in local testing and fixed: a node-budget abort
  unwinds past the un-apply calls, leaving the board mutated. `root`
  now saves the board and restores it on abort.

## Local verification (before grade-local)
- Move gen: start position 7 black moves; single jump, double jump
  (c3-e5-c7), apply/unapply round-trip all verified.
- Speed: ~47k nodes/s in the opening (12,000 nodes in ~0.25 s),
  ~125k nodes/s in sparse positions. Worst-case trial clock use is
  well inside 360 s.
- Determinism: board unchanged after every root call (asserted over
  8 self-play plies).

## Grade-local (practice trial-0, --driver process)
- Commit 690c947, Python 3.13.18 standalone (no docker on this box).
- Elo 1047: 3 wins, 13 draws, 8 losses over 24 games; spare plies 937.
  Trial ran 154.8 s, exit 0, no protocol errors, no crashes.
- Per game: even vs level 4 (depth-6, 1087) with wins at games 4/6/19;
  0 wins vs level 5 (depth-8, 1235); 2 draws vs level 6 (nodes-32k).
  Most draws by the 40-ply no-capture rule; losses by no_moves.
- Clock: our thinking 149,267 ms of the 360,000 ms budget over 1,216
  moves (mean 123 ms, max 397 ms) — about 211 s unused.

## v2 ideas
- Raise the node budget: BUD 12000 -> ~20000 (est. ~250 s of clock).
  That alone should buy depth and beat depth-8 more often.
- King piece-square terms and a back-rank bonus; tune king value
  (180 vs the house's 130).
- Track completed search depth per move; deepen in the endgame
  where nodes are cheap.
- Endgame play lost several no_moves games: add king centralisation
  and mobility terms so it does not drift into no-move losses.
