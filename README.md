# Bus entry

This repository contains a small Python 3.13 program that writes the selected bus sentence to `entry.txt`. It uses only the Python standard library and does not use the network.

## Run

From the repository root, run:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates `out/` when needed and writes `out/entry.txt`. The file contains the sentence encoded as UTF-8 bytes, with no trailing newline. The character count is printed to standard error. `MAKEFUN_OUTPUT_DIR` selects the output directory; when it is unset, `OUTPUT_DIR` is used, and when both are unset the program uses `/output`.

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/AARenor/mf_u_zbgdsb_your_bus_drove_right__2_0847/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/AARenor/mf_u_zbgdsb_your_bus_drove_right__2_0847/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
