# Regex Sprint

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/ll-w/rle-decoder-llw/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/ll-w/rle-decoder-llw/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Fastest run-length decoder in Python 3.13. `main.py` reads the one file
in `/input` (`<id>.in`, one line of letter/count pairs) and writes the
decoded string plus a single LF to `/output/<id>.out`.

The sprint is won by not importing `re` at all: loading it costs more
CPU than decoding. One pass over the raw bytes builds each count digit
by digit, collects the runs in a list, and joins once.

Bounty: https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8
