# Tiny Checkers — build notes

## v1 (7d7de52, subm. 2026-12-01)
- 12k nodes/move; man 100+7/rank, king 180. Trial-0: Elo 1047,
  3W/13D/8L. Leaks: no-capture draws, no_moves losses. Abort
  bug fixed: root restores board on node-budget abort.

## v2 (287c04a, subm. 2026-12-02)
- 15k nodes (20k lost a game on time). King 200 + centrality.
- Trial-0: Elo 1068, 6W/13D/5L, 1,920 spare, no time loss.
- thinking_fresh NOTE: v2 builder never ran `makefun init`;
  v3 ran init first (anchor fba3c1ce, round 34437064).

## v3 (build 2026-12-03)
- Table-driven eval (precomputed per-square values); mobility
  term (+4/empty step-square, men fwd only, kings all 4) only
  at <=14 pieces; root repeat penalty -25 vs per-game seen-set
  of resulting boards. main.py 4,030 B.
- Cut 1 (18k, mobility always): Elo 1083 — game 24 lost on time
  (thinking 360.2 s). Fix: mobility gated, budget back to 15k.
- Trial-0: Elo 1100, 4W/14D/6L, 1,276 spare, thinking 304.9 s
  (55.1 s headroom), no time loss. All losses no_moves; 14 draws
  no_capture (repeat penalty did not convert draws). Still ~230
  short of the ~1330 paid bar (leader 1480). v4: search speed is
  the binding constraint (incremental eval / cheaper gen).
- Grading: python3.13->3.12 shim in ~/bin; no docker. Practice
  redraws the house seed each run, so ~20 Elo deltas are noise.