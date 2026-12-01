# Checkers engine (4 KB)

A compact English-draughts engine in a single `main.py` (standard library
only, no model calls, no clock in the search).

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
