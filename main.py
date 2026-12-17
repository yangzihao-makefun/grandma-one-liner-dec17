#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

At most 120 characters, and it must really be a
text a grandma would send. Grandma humour runs on
two rails: food containers as family law, and love
expressed as a gentle legal trap. So the line
promotes the good Tupperware -- every family has
exactly one container that matters -- into an
inheritance with conditions. "Legally have to
visit" is the joke and the affection at once: she
is not asking for a visit, she has engineered one,
and the grandchild reading it knows the container
is already labelled.
"""

import os

# Revision: container law stays, legal trap stays;
# nothing else fits in 120 characters anyway.


def text():
    # One line under the 120-character cap, in her
    # voice: container law plus a visiting trap.
    line = (
        "I put your name on the good Tupperware, so "
        "now you legally have to visit to get it back."
    )
    assert len(line) <= 120
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
