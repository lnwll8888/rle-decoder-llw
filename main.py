"""Regex Sprint: fast run-length decoder.

Reads the single test file in /input and writes the decoded line to the
matching file in /output. Splitting on the letters with one compiled
pattern keeps the whole parse in C; the Python side only multiplies each
letter by its count and joins once.
"""

import os
import re

_split = re.compile(rb"([a-z])").split


def decode(data: bytes) -> bytes:
    parts = _split(data.strip())
    return b"".join(
        letter * int(count) for letter, count in zip(parts[1::2], parts[2::2])
    )


def main() -> None:
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        out = os.path.join("/output", name[:-3] + ".out")
        with open(out, "wb") as f:
            f.write(decode(data) + b"\n")
    else:
        chunks = []
        while True:
            chunk = os.read(0, 1 << 20)
            if not chunk:
                break
            chunks.append(chunk)
        os.write(1, decode(b"".join(chunks)) + b"\n")


if __name__ == "__main__":
    main()
