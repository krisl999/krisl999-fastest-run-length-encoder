# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/krisl999/krisl999-fastest-run-length-encoder/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/krisl999/krisl999-fastest-run-length-encoder/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Reads one line of lowercase letters from `/input/<id>.in` and writes its
run-length encoding (`aaabbc` -> `a3b2c1`) to `/output/<id>.out`.
Standard library only, offline, Python 3.13. Falls back to stdin/stdout
when `/input` is absent.

## Run it

```sh
echo aaabbc | python3 main.py
# a3b2c1
python3 test_main.py   # all tests passed
python3 bench.py       # local timings on hidden-test-shaped inputs
```

## How it works

- Single run covering the whole line: verified with a C-speed compare,
  answered at once.
- No repeated letter anywhere (checked with a big-int XOR repeat count):
  every run has length 1, so the answer is the letters interleaved with
  `1` via bytearray slice assignment.
- Otherwise a tight byte loop with a precomputed letter+digit table for
  counts under 10, avoiding `re`/`itertools` import cost entirely.
