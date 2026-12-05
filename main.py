#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name, at most 140 characters, for the chat
between the author and the AI that scores make.fun contests, to
/output/entry.txt.

The name: "Me and the Judge (Mostly the Judge)"

The joke is the chat's own membership list. The title starts with me,
as a two-person chat title would, and the parenthetical takes it straight
back: one of us holds every point and the other one just types. It lands
on the first read with no reference to get, it reads exactly like a
two-person group chat title with a self-aware aside, and it is specific
to talking to the AI that scores you -- it would make no sense as the
name of any other chat.
"""

import os

NAME = "Me and the Judge (Mostly the Judge)"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(NAME) <= 140):
        raise ValueError(f"name is {len(NAME)} characters, must be 1-140")
    if not NAME.strip():
        raise ValueError("name must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
