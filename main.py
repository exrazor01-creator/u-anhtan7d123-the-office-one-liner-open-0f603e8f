"""The Office One-Liner Open entry.

Writes one original joke about office life to /output/entry.txt
(falling back to ./entry.txt if /output cannot be created).

The joke turns on a meeting about too many meetings: it runs twenty
minutes over, so the fix for the meeting problem is another meeting —
a follow-up to discuss the follow-up. It sounds like something a real
coworker would say out loud in the break room, with no stock
meeting-room phrases.

Pure Python standard library only.
"""

LINE = (
    "My manager called a meeting about why we have too many meetings. "
    "It ran twenty minutes over, so we booked a follow-up to discuss "
    "the follow-up."
)


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > 280:
        raise ValueError(f"LINE is {len(line)} chars, over the 280-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-280 chars, no trailing newline)"
        )


def main() -> None:
    validate(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
