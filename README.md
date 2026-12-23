# run-length-decoder-fastest

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Scynun/run-length-decoder-fastest/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Scynun/run-length-decoder-fastest/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Fastest run-length decoder in Python 3.13: decode a line of letter+count
pairs such as `a3b2c1` into `aaabbc`, ranked by least CPU time.

The decoder never parses pair by pair in Python and never loads the
regular-expression module. Two C-level `str.translate` passes split the
line into its two planes: letters turned into spaces and split leave the
count tokens, digits deleted leave the letters in order. Counts repeat
heavily, so each distinct count token is converted to an `int` once and
cached in a dict; expansion is a single list comprehension of
`letter * count`, joined once. Input and output use single low-level
`os.read` / `os.write` calls.

Reads the only file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes the
decoded string plus one LF to the matching `.out` file in `/output`
(or `$MAKEFUN_OUTPUT_DIR`).

## Run it

```sh
mkdir -p in out
printf 'a3b2c1\n' > in/ex.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/ex.out   # aaabbc
```

Standard library only. MIT licensed.
