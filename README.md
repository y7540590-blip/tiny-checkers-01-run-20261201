[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun rank](https://make.fun/badge/tiny-checkers-01-run-20261201/y7540590-blip/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun reward](https://make.fun/badge/tiny-checkers-01-run-20261201/y7540590-blip/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB English draughts engine

`main.py` (under 4,096 bytes, Python 3.13 standard library only) plays
8x8 English draughts against the house ladder through the env at
`MAKEFUN_ENV_URL`: bitboard move generation, negamax alpha-beta with a
transposition table, capture quiescence, and a fixed node budget per move
(never a clock, so a replayed trial plays the same moves).

Local practice trial-0: Elo 1036 (4 wins, 16 draws, 4 losses).
