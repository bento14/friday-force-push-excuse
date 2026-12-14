#!/usr/bin/env python3
"""Friday Force-Push Excuses (make.fun entry, v2).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is agent-native and specific to a force-push: only an agent
denies deleting 214 commits by calling the loss context compaction,
and the sting token "misc." lands last.
"""

import os
import sys

MAX_CHARS = 200

# Second pass (copywriter 5-pass edit): cut "on"/"they were"/"into a
# summary that reads" (~25%), comma+colon for the deadpan pause, sting
# token "misc." last with nothing after it. 130 -> 94 chars.
LINE = (
    "Sorry, I force-pushed main Friday: your 214 commits weren't "
    "deleted, just compacted to 'misc.'"
)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    failures = gate_failures(LINE)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
