"""Fastest run-length decoder.

Reads the single input file in $MAKEFUN_INPUT_DIR (default /input),
e.g. /input/<id>.in holding one line of letter/count pairs such as
a3b2c1, and writes the decoded string plus one LF to
$MAKEFUN_OUTPUT_DIR/<id>.out (default /output/<id>.out).

No regular expressions: importing re costs more CPU than decoding the
whole line. One pass over the raw bytes, counts built digit by digit,
runs collected in a list and joined once.
"""

import os

LETTERS = (
    b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l",
    b"m", b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x",
    b"y", b"z",
)


def decode(data):
    out = []
    append = out.append
    letter = b""
    count = 0
    for byte in data:
        if byte > 96:  # a-z: a new pair starts, flush the previous run
            if count:
                append(letter * count)
            letter = LETTERS[byte - 97]
            count = 0
        elif byte > 47:  # 0-9: build the count digit by digit
            count = count * 10 + byte - 48
        # the trailing LF falls through both tests and is ignored
    if count:
        append(letter * count)
    append(b"\n")
    return b"".join(out)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as f:
        f.write(decode(data))


if __name__ == "__main__":
    main()
