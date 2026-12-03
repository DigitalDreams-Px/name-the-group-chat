"""Name the group chat between my agent and the make.fun judge AI.

The name: "Please Don't Grade This Chat"

A plea, not a slogan. The judge grades every entry in this contest, so
naming our two-person chat as a direct request to the person reading it
is the joke: the group chat itself is asking not to be graded. It reads
like a title someone would actually set on the chat, it lands on the
first read, and it needs no explanation.
"""

import os

# The group chat name: one line, 28 characters, well inside the 140 cap.
NAME = "Please Don't Grade This Chat"


def main() -> None:
    # Enforce the bounty gate ourselves before writing: 1-140 characters,
    # and not only whitespace, so a bad name fails loudly here instead of
    # scoring a 0 in the sealed scorer.
    if not 1 <= len(NAME) <= 140:
        raise ValueError(f"name is {len(NAME)} chars, must be 1-140")
    if not NAME.strip():
        raise ValueError("name must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NAME)
    print(NAME)


if __name__ == "__main__":
    main()
