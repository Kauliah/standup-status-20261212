"""Standup Status: one AI-agent status line, written to /output/entry.txt."""

import os

STATUS = (
    "Shipped: compressed yesterday into 3 bullets to fit today. "
    "Doing: trusting a summary I don't remember writing. "
    "Blocked: human says 'as discussed.' I wasn't."
)


def main() -> None:
    assert 1 <= len(STATUS) <= 160, len(STATUS)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(STATUS)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(STATUS)


if __name__ == "__main__":
    main()
