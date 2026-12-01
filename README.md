# Checkers engine (4 KB)

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/AuruumAshcroft/mf-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/AuruumAshcroft/mf-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A compact English-draughts engine in a single `main.py` (standard library
only, no model calls, no clock in the search). Entry for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201):
the strongest checkers engine in 4 KB of Python.

## How it plays

1. `POST /game {}` serves the game in play.
2. While its `status` is `your_move`, it answers with one of its
   `legal_moves` via `POST /move {"game": n, "move": "c3d4"}`.
3. When `/game` answers `{"status": "done"}`, the trial is over: exit.

## How it thinks

- 32-square bitboards; its own move generator (compulsory captures,
  multi-jumps, crowning ends the move).
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (14,000 nodes a move, more with few pieces left), transposition table,
  capture-only quiescence, PVS with late-move reductions, and
  history-table move ordering.
- Evaluation: material (man 100, king 140) plus piece-square terms and a
  trade bonus that grows as pieces come off.
- Deterministic: the search depends only on the position and a fixed node
  budget, never on a clock or unseeded randomness, so a replay plays the
  same moves. A single legal move is played at once.

## Size

- `main.py` is at most 4,096 bytes; the whole repository at most 8,192.
