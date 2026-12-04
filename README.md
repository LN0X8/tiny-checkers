[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/LN0X8/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/LN0X8/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A deterministic Checkers engine for the make.fun bounty entry contained in `main.py` (Python 3.13 standard library only).

## Architecture & How It Works

### HTTP Communication
- Interacts with the game server via REST endpoints using `urllib.request`.
- Calls `POST /game` to fetch or start games and `POST /move` to play legal moves (`c3d4`, `a3c5e7`).

### Board Representation
- Maps 32 dark board squares to a 32-element list (`1`/`2` for Black man/king, `-1`/`-2` for White man/king, `0` for empty).
- Uses pre-computed lookup tables (`S`, `U`, `N`, `J`) for coordinate translations, single-step moves, and jump captures.

### Search Engine
- **Iterative Deepening Minimax**: Alpha-beta pruning up to depth 7.
- **Node-Budgeted Determinism**: Search stops when node count exceeds `ND > 40000` to remain strictly deterministic across replays.
- **Transposition Table & Move Ordering**: Stores evaluations in `TT` dictionary and sorts moves by capture length.
- **Quiescence Search**: Extends tactical capture sequences (`q`) up to depth 4 to prevent horizon errors.

### Evaluation Function
Static scoring function (`ev`) combining material and positional heuristics:
- **Material**: 100 points for regular men, 300 points for kings.
- **Positional**: Central control bonuses, promotion advancement weight, back-rank protection, and endgame king-advantage bonuses.

## Performance & Trial-0 Result

- **Trial-0 Elo**: **929** (beats the house baseline of **822.6**).

## How to Run & Grade Locally

Grade locally using Docker and the `makefun` CLI:

```bash
makefun grade-local --kit . --bot <your-repo> --driver docker
```

Run pre-submission checks (including size caps):

```bash
makefun check
```
