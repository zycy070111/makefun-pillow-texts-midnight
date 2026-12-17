#!/usr/bin/env python3
"""Send the text your pillow would send you at midnight.

It opens like every ill-advised late-night message ("u up?"), then
itemises the grievances only a pillow could log: drool, head-butts,
and being flipped to the cool side by the actual snorer.
"""

import os
from pathlib import Path

# Midnight texts are terse, so this competition caps the line at 140.
TEXT_LIMIT = 140


def compose_midnight_text() -> str:
    """Build the pillow's message from its opening, evidence, and jab."""
    opener = "u up? "
    evidence = "six hours of drool, three head-butts, and you still "
    accusation = "flip me over like I'm the one who snores."
    return opener + evidence + accusation


def audit_midnight_text(message: str) -> None:
    """Hold the message to the format a real midnight text would keep."""
    assert message, "a blank text sends nothing at all"
    assert "\n" not in message, "one text, one line, no paragraph breaks"
    assert len(message) <= TEXT_LIMIT, (
        f"text runs {len(message)} chars, past the {TEXT_LIMIT} limit"
    )
    assert message.startswith("u up?"), "it has to open like a midnight text"
    assert message.endswith("."), "the pillow punctuates its complaint"
    # Each logged grievance earns its place; none may be trimmed away.
    for grievance in ("drool", "head-butts", "flip me over", "snores"):
        assert grievance in message, f"the {grievance!r} grievance is missing"
    assert message == message.strip(), "no stray padding around the text"
    # The pillow kept receipts: the hours and head-butts stay counted.
    assert "six hours" in message and "three" in message, "keep the tally"


def deliver_midnight_text() -> None:
    """Check the text, save it as the entry, and report its length."""
    message = compose_midnight_text()
    audit_midnight_text(message)
    inbox = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    inbox.mkdir(parents=True, exist_ok=True)
    (inbox / "entry.txt").write_text(message + "\n", encoding="utf-8")
    print(f"{len(message)}/{TEXT_LIMIT} chars: {message}")


if __name__ == "__main__":
    deliver_midnight_text()
