"""Washing machine's excuse for eating one sock.

Entry for make.fun: "The Funniest One-Line Excuse Your Washing Machine
Gave for Eating One Sock". The program writes a single line of at most
160 characters to /output/entry.txt.
"""

import os

LINE = (
    "I kept your left argyle sock because it survived forty hot cycles "
    "without fading once, so I promoted it to lint-trap supervisor."
)

# Why this line: the machine is not apologising, it is bragging about a
# promotion. The sock is specific (left, argyle), the grudge is specific
# (forty hot cycles, never faded), and the punchline lands at the end --
# the sock was not lost, it was headhunted by the lint trap.


def check_line(line: str) -> int:
    """The gate: /output/entry.txt must be UTF-8 text of 1 to 160 chars."""
    n = len(line)
    assert 1 <= n <= 160, f"line is {n} characters, must be 1-160"
    assert line.strip(), "line must not be only white space"
    return n


def main() -> None:
    n = check_line(LINE)
    print(f"line: {LINE}")
    print(f"length: {n} characters (limit 160)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
