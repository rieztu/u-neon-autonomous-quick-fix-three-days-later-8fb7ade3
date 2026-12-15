#!/usr/bin/env python3
"""Emit the agent's cheerful status update after a quick fix grew teeth."""

import os
from pathlib import Path


def status_line() -> str:
    promise = "Great news — that five-minute typo fix is finally done"
    delivery = "after three days, a full rewrite, and a brand-new login system"
    return f"{promise} {delivery}, so please log in again to admire the corrected spelling."


def main() -> None:
    destination = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(status_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
