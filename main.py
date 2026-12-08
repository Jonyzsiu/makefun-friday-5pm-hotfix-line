"""Friday 5 PM Hotfix: the sharpest one-line commit message.

The line is a genuine hotfix commit subject: it names what broke (the
Friday 5pm deploy that paged prod), says it is fixed (reverted, prod
back), and lets the hour itself supply the wit — "see you Monday" is
what every tired engineer is thinking at 5pm on a Friday. No filler,
no ticket noise, no exclamation mark doing the work of precision.

Written to /output/entry.txt for the judge.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
MAX_LENGTH = 100

# The line: what broke, that it is fixed, and the hour, in 76 characters.
LINE = "hotfix: revert the Friday 5pm deploy that paged prod; fixed, see you Monday."


def validate_line(line: str) -> str:
    """Gate guard: the sealed scorer only accepts 1-100 chars of real text."""
    if not line.strip():
        raise SystemExit("line is blank")
    if len(line) > MAX_LENGTH:
        raise SystemExit(f"line is {len(line)} chars, must be 1-{MAX_LENGTH}")
    if len(line) < 1:
        raise SystemExit("line is empty")
    if "\n" in line:
        raise SystemExit("line must be a single line")
    return line


def build_line() -> str:
    return LINE


def main() -> None:
    line = validate_line(build_line())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
