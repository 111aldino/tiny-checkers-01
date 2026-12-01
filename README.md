# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/111aldino/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/111aldino/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in one Python file of at most 4,096
bytes, standard library only. It plays the make.fun gauntlet through the env
at `MAKEFUN_ENV_URL`: `POST /game` serves the game in play, `POST /move`
plays a move, `POST /resign` gives a game up.

Search: negamax alpha-beta with iterative deepening under a fixed node
budget (never a clock, so replays match), transposition table, capture
quiescence, killer/history move ordering and late-move reductions.
Evaluation: material (man 100, king 300) plus piece-square terms for
advancement, centre and back-rank guard, with a king bonus in sparse
endgames. A move is resigned only when the completed search scores it
hopeless.
