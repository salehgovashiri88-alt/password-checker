#!/usr/bin/env python3
"""Local password feedback using zxcvbn; passwords are never stored or sent."""

from __future__ import annotations

import argparse
import getpass
import sys
from typing import Any

try:
    from zxcvbn import zxcvbn
except ImportError as exc:  # pragma: no cover - exercised by CLI when not installed
    raise SystemExit(
        "Missing dependency. Install it with: python -m pip install -r requirements.txt"
    ) from exc


SCORE_LABELS = {
    0: "Very guessable",
    1: "Weak",
    2: "Fair",
    3: "Good",
    4: "Hard to guess",
}


def evaluate_password(password: str) -> dict[str, Any]:
    """Return zxcvbn's local estimate for a non-empty password string."""
    if not isinstance(password, str) or not password:
        raise ValueError("Password must not be empty")
    return zxcvbn(password)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Estimate password guessability locally with zxcvbn."
    )
    parser.parse_args()
    try:
        password = getpass.getpass("Enter a sample password (input is hidden): ")
        result = evaluate_password(password)
    except (EOFError, KeyboardInterrupt):
        print("\nCancelled.")
        return 130
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    score = int(result["score"])
    print(f"Estimated guessability: {SCORE_LABELS[score]} ({score}/4)")
    feedback = result.get("feedback", {})
    warning = feedback.get("warning")
    suggestions = feedback.get("suggestions", [])

    if warning:
        print(f"Note: {warning}")
    for suggestion in suggestions:
        print(f"Suggestion: {suggestion}")
    if not warning and not suggestions:
        print("No obvious improvement was suggested by this estimator.")
    print("This is an estimate, not a guarantee of account security.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
