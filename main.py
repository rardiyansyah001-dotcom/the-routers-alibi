"""The Router's Alibi — one funny line from a WiFi router.

The program writes a single line to /output/entry.txt: the excuse a WiFi
router gives for dropping the connection at the worst possible moment.
Deterministic, stdlib only, no network, no input files.
"""

import os

# The line: the router's alibi, in its own voice. First person, one concrete
# worst moment (mid-vows), a flimsy excuse (commitment-phobia), and a closing
# swerve (ghosting as its job). 140 characters max per the gate.
LINE = (
    "I cut out the second you said 'I do' \u2014 I can't do that kind of "
    "commitment. I'm a router; ghosting is literally my job."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
