"""Local benchmark on hidden-test-shaped inputs (median of 7)."""
import random
import time

from main import encode

rng = random.Random(1)


def gen(kind):
    if kind == "alt":
        return b"wj" * 102500
    if kind == "alpha":
        return (b"uvwxyzabcdefghijklmnopqrst" * 8000)[:200000]
    if kind == "ab":
        return bytes(rng.choice(b"ab") for _ in range(378000))
    if kind == "az":
        return bytes(rng.choice(b"abcdefghijklmnopqrstuvwxyz")
                     for _ in range(212000))
    if kind == "abc":
        out = bytearray()
        while len(out) < 704791:
            out += bytes([rng.choice(b"abc")]) * rng.randint(1, 10)
        return bytes(out[:704791])
    if kind == "long":
        return b"f" * 900000
    out = bytearray()
    while len(out) < 900000:
        out += bytes([rng.randint(97, 122)]) * rng.randint(1, 4)
        if rng.random() < 0.001:
            out += bytes([rng.randint(97, 122)]) * rng.randint(100, 5000)
    return bytes(out[:900000])


for kind in ("alt", "alpha", "ab", "az", "abc", "long", "mix"):
    s = gen(kind)
    times = []
    for _ in range(7):
        t0 = time.perf_counter()
        encode(s)
        times.append((time.perf_counter() - t0) * 1000)
    print(f"{kind:6s} n={len(s):7d}  {sorted(times)[3]:7.2f} ms")
