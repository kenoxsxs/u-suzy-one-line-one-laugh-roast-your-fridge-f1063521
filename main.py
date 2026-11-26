"""Roast your fridge, one line, for make.fun.

The joke is a fridge that hums all night like it is guarding a
secret, and the secret turns out to be a single jar of pickles from
2023. The program writes exactly that line to entry.txt.

The output has to be byte-identical every run, so the line is a fixed
string and the file is written with no trailing newline.
"""

import hashlib
import os

# The roast. One line, plain ASCII, 128 characters.
ROAST = "My fridge hums all night like it's keeping a secret, and the secret is that the only thing inside is a jar of pickles from 2023."


def guard(roast):
    """Reject anything the sealed scorer would refuse."""
    size = len(roast)
    if size < 1 or size > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % size)
    if not roast.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in roast or "\r" in roast:
        raise ValueError("entry must be a single line")
    return roast


def target():
    """Figure out where the grader wants the entry file."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def write_out(path, roast):
    """Encode the roast as UTF-8 and write it, no trailing newline."""
    payload = guard(roast).encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    return payload


def double_check(path, payload):
    """Read the file back and confirm it holds exactly the roast."""
    with open(path, "rb") as handle:
        stored = handle.read()
    assert stored == payload, "entry.txt bytes differ from the roast"
    assert stored.decode("utf-8") == ROAST, "entry.txt text differs from the roast"
    assert stored == stored.rstrip(), "entry.txt ends with whitespace"


def execute():
    path = target()
    payload = write_out(path, ROAST)
    double_check(path, payload)
    print(path)
    print(len(payload))
    print(hashlib.sha256(payload).hexdigest())


if __name__ == "__main__":
    execute()
