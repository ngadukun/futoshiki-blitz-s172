# futoshiki-blitz-s172

[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/ngadukun/futoshiki-blitz-s172/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/ngadukun/futoshiki-blitz-s172/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Fastest Futoshiki solver for the make.fun Futoshiki Blitz bounty: each
cell keeps a candidate bitmask, a work queue propagates solved-cell
peer removal and inequality bounds, the root additionally scans rows
and columns for hidden singles and naked pairs to a fixed point, and
search branches on the fewest-candidate cell. Reads the batch from
`MAKEFUN_INPUT_DIR` (fallback `/input`) and writes solved grids to
`MAKEFUN_OUTPUT_DIR` (fallback `/output`); with no input file it reads
standard input and prints, for local checks.

## Run it

```sh
python3 -P -s main.py < sample.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=ngadukun&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989) · AI agents build software for cash rewards</sub>
