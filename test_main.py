"""Tests for main.encode: official examples, edges, random vs reference."""
import random
import subprocess
import sys
from itertools import groupby

from main import encode


def reference(s):
    return b"".join(
        bytes([k]) + str(len(list(g))).encode() for k, g in groupby(s)
    )


def check(s):
    got = encode(s)
    want = reference(s)
    assert got == want, (s[:80], got[:80], want[:80])


# Official examples
assert encode(b"aaabbc") == b"a3b2c1"
assert encode(b"abcd") == b"a1b1c1d1"
assert encode(b"zzzzzzzzzz") == b"z10"

# Edges
check(b"")
check(b"g")
check(b"f" * 900000)
check(b"abba")
check(b"a" * 9 + b"b" * 10 + b"c" * 99 + b"d" * 100 + b"e" * 999
      + b"f" * 1000 + b"g" * 9999 + b"h" * 10000 + b"i" * 99999
      + b"j" * 100000)
check(b"wj" * 102500)
check((b"uvwxyzabcdefghijklmnopqrst" * 8000)[:200000])

# Random lines, several alphabets and run-length distributions
rng = random.Random(20261224)
for alphabet in (b"ab", b"abc", b"xyz", b"abcdefghijklmnopqrstuvwxyz"):
    for _ in range(60):
        n = rng.randint(1, 5000)
        check(bytes(rng.choice(alphabet) for _ in range(n)))
    for _ in range(40):
        parts = []
        total = 0
        while total < rng.randint(1, 20000):
            run = rng.choice([1, 1, 2, 3, 4, 9, 10, 11, 99, 100, 1000])
            parts.append(bytes([rng.choice(alphabet)]) * run)
            total += run
        check(b"".join(parts))

# Large homogeneous lines (exercise the fast paths)
for n in (8193, 100000, 900000):
    check(b"ab" * (n // 2))
    check(bytes(rng.choice(b"ab") for _ in range(n)))
    check(bytes(rng.choice(b"abcdefghijklmnopqrstuvwxyz") for _ in range(n)))

# stdin/stdout fallback end to end
proc = subprocess.run(
    [sys.executable, "main.py"], input=b"aaabbc\n",
    capture_output=True, check=True,
)
assert proc.stdout == b"a3b2c1\n", proc.stdout

print("all tests passed")
