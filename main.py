#!/usr/bin/env python3
"""Last Words at 1 Percent - make.fun entry.

Writes the one-line last words to /output/entry.txt (UTF-8).

The entry: If this phone dies at 1%, tell my group chat I loved them,
tell my boss the report is in my drafts, and tell my charger I forgive it.
"""

import sys
from pathlib import Path

ENTRY = "If this phone dies at 1%, tell my group chat I loved them, tell my boss the report is in my drafts, and tell my charger I forgive it."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate_entry(text):
    """Competition gate: the entry must be 1-200 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 chars, got %d" % len(text))
    # No leading/trailing whitespace: a stray space would silently change the entry.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # A last-words line is one complete sentence that says goodbye.
    if not text.endswith("."):
        raise ValueError("last words must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("last words must be at least 5 words")
    # The joke only works if the dying phone is at 1%.
    if "1%" not in text:
        raise ValueError("last words must mention 1%")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
