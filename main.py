"""Fastest run-length encoder for make.fun.

Reads one line of lowercase letters from /input/<id>.in and writes its
run-length encoding (aaabbc -> a3b2c1) to /output/<id>.out.
Falls back to stdin/stdout when /input is absent (local testing).
"""
from os import listdir

# PAIRS[c - 97][n] == bytes([c]) + str(n).encode() for n in 0..9
PAIRS = [[bytes([c]) + str(n).encode() for n in range(10)] for c in range(97, 123)]


def _repeats(s):
    """Count positions i where s[i] == s[i + 1], using big-int XOR (C speed)."""
    n = len(s)
    x = int.from_bytes(s, "little")
    return (x ^ (x >> 8)).to_bytes(n, "little").count(b"\x00")


def encode(s):
    n = len(s)
    if n == 0:
        return b""
    if n > 8192:
        # Single run covering the whole line: verify in C, answer at once.
        if s[:64] == bytes([s[0]]) * 64 and s == bytes([s[0]]) * n:
            return bytes([s[0]]) + str(n).encode()
        # No repeated letter anywhere: every run has length 1, so the
        # answer is the letters interleaved with b"1" (slice assignment).
        if not (_repeats(s[:4096]) or _repeats(s[n // 2:n // 2 + 4096])
                or _repeats(s[-4096:])) and _repeats(s) == 0:
            out = bytearray(2 * n)
            out[0::2] = s
            out[1::2] = b"1" * n
            return bytes(out)
    out = bytearray()
    extend = out.extend
    append = out.append
    pairs = PAIRS
    prev = s[0]
    cnt = 1
    for c in s[1:]:
        if c == prev:
            cnt += 1
        else:
            if cnt < 10:
                extend(pairs[prev - 97][cnt])
            else:
                append(prev)
                extend(str(cnt).encode())
            prev = c
            cnt = 1
    if cnt < 10:
        extend(pairs[prev - 97][cnt])
    else:
        append(prev)
        extend(str(cnt).encode())
    return bytes(out)


def main():
    try:
        name = listdir("/input")[0]
    except (FileNotFoundError, IndexError):
        import sys
        data = sys.stdin.buffer.read()
        sys.stdout.buffer.write(encode(data.strip()) + b"\n")
        return
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "wb") as f:
        f.write(encode(data.strip()) + b"\n")


if __name__ == "__main__":
    main()
