"""One-line alarm clock review for the make.fun bounty.

Writes a single review line (1-140 characters) to /output/entry.txt,
exactly as the kit's program/v1 harness requires. Falls back to a local
output folder when /output is not writable, so the entry can be tested
on a development machine without changing what the grader sees.
"""

import os

# Final line, tightened after the first test run (119 -> 117 chars):
# dropping "A" makes the landlord land faster in one bleary breath and
# keeps every character working toward the eviction/rent-back twist.
REVIEW = (
    "★★★★★ Tiny landlord: evicts me at 6:30, then rents my own bed "
    "back through the snooze button, nine minutes at a time."
)


def output_path():
    """Return /output/entry.txt when possible, else ./output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def check_gate(line):
    """Mirror the sealed gate: UTF-8 text, 1-140 chars, not only space."""
    assert line.strip(), "review must not be only white space"
    assert 1 <= len(line) <= 140, f"review must be 1-140 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "review must be one line"
    line.encode("utf-8")  # raises if the line is not encodable as UTF-8


def main():
    line = REVIEW.strip()
    check_gate(line)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    print(f"({len(line)} characters -> {path})")


if __name__ == "__main__":
    main()
