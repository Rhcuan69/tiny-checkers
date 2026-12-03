# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Rhcuan69/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Rhcuan69/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — a make.fun bounty entry.

## Engine

`main.py` (4,091 bytes, pure stdlib) plays English draughts against the
make.fun house ladder over the env protocol:

- **Bitboards**: three ints (black, white, kings) + side to move, with a
  precomputed neighbour table for all 32 dark squares.
- **Move generation**: compulsory captures with full multi-jump search,
  crowning ends the move, kings step/jump in all four diagonal directions.
  Cross-checked vs an independent reference generator: 0 mismatches over
  400 random positions; perft from the start is 7 / 49 / 302.
- **Search**: negamax with alpha-beta, a transposition table, TT-move /
  capture-value / promotion ordering, capture extension past depth 0, and
  iterative deepening at the root under a fixed node budget — never a wall
  clock, so live and replay trials agree move for move.
- **Evaluation** (black perspective): man 100 + advancement and file-centre
  bonuses, king 200 + centre bonuses, and a trade term mirroring the house
  ladder's own evaluation.
- **Clock safety**: node budgets shrink with material (8k / 14k / 30k per
  move) and taper deterministically once the trial's cumulative node count
  passes 5M / 8M nodes, so a 24-game trial finishes inside the 360 s clock.

## Testing

- Move-gen cross-check vs an independent reference: **0 / 400 mismatches**.
- Speed: **~56–95k nodes/sec** on a single CPU.
- Head-to-head vs the house baseline (checkers-lite, fixed depth 7):
  **4 wins, 2 draws, 0 losses in 6 games**. My engine used 3.0–10.2 s per
  game vs lite's 9.9–50.1 s.
- Practice trial vs the real env server (trial-1 gauntlet): **all 24 games
  completed, 5 wins / 12 draws / 7 losses**, mostly vs house level 4
  (depth-6, rated 1087). Clock: **148 s of 360 s used** (max single think
  2.3 s, all 1,298 calls HTTP 200).

## License

MIT — see `LICENSE`.
