"""Fastest run-length decoder.

Reads the single /input/<id>.in file (or $MAKEFUN_INPUT_DIR), decodes
letter+count pairs such as a3b2c1 into aaabbc, and writes the result plus
one LF to /output/<id>.out (or $MAKEFUN_OUTPUT_DIR).

Method: turn every letter into a space and split, which leaves the counts
as tokens; delete every digit, which leaves the letters in order.  Both
are single C-level passes over the line, so no regular expression module
is loaded and no Python loop walks the input character by character.
Counts repeat heavily (most are one or two digits), so each distinct
count token is converted to an int once and cached in a dict; expansion
is one list comprehension of letter * count, joined once.  Files are
read and written with single low-level os calls.
"""

import os

SPACE = str.maketrans("abcdefghijklmnopqrstuvwxyz", " " * 26)
DELETE = {48: None, 49: None, 50: None, 51: None, 52: None, 53: None,
          54: None, 55: None, 56: None, 57: None, 10: None}


def main():
    environ = os.environ
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    fd = os.open(in_dir + "/" + name, os.O_RDONLY)
    data = os.read(fd, 2097152)
    if len(data) == 2097152:  # longer than any valid line; drain anyway
        chunks = [data]
        while True:
            chunk = os.read(fd, 2097152)
            if not chunk:
                break
            chunks.append(chunk)
        data = b"".join(chunks)
    line = data.decode()
    counts = line.translate(SPACE).split()
    letters = line.translate(DELETE)
    values = {token: int(token) for token in set(counts)}
    pieces = [letter * values[count] for letter, count in zip(letters, counts)]
    pieces.append("\n")
    out = "".join(pieces).encode()
    fd = os.open(out_dir + "/" + name[:-3] + ".out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o666)
    written = os.write(fd, out)
    while written < len(out):  # regular files write in full; stay correct
        written += os.write(fd, out[written:])


main()
