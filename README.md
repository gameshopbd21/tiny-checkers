# Crownshard — The 4-Kilobyte Grandmaster

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gameshopbd21/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gameshopbd21/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Crownshard is a pocket grandmaster in a single 4 KB file: it hunts
crowns with bitboard jumps, alpha-beta search, a transposition table,
killer moves, PVS and capture quiescence, deepening to a fixed node
budget — deterministic, no clock — through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).
