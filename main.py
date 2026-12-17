#!/usr/bin/env python3
"""Emit a three-word production outage alert with a parenthetical reason."""

import os

ALERT = (
    "Rollback Failed Successfully "
    "(prod now runs the bug, the fix, and the apology email draft)"
)


def validate(alert: str) -> None:
    """Guard the format: exactly three words before the parenthesis."""
    head, separator, _reason = alert.partition(" (")
    if not separator or len(head.split()) != 3:
        raise ValueError("alert must have exactly three words before '('")
    if not alert.endswith(")") or len(alert) > 140 or "\n" in alert:
        raise ValueError("alert must be one line of at most 140 characters")


def main() -> None:
    validate(ALERT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ALERT + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
