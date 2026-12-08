"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one deadpan excuse (144 chars) to /output/entry.txt.
Pure standard library only: the grader runs Python with stdlib only.
"""

import os

LINE = "The outage was my cron job's fault: it ran at 3 a.m. as scheduled, deleted the backups as scheduled, and filed the incident report as scheduled."

MAX_CHARS = 180


def validate(line):
    """Gate: /output/entry.txt must be UTF-8 text of 1-180 chars, not only whitespace."""
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError("entry must be 1-%d chars, got %d" % (MAX_CHARS, len(line)))
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")
    return line


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
