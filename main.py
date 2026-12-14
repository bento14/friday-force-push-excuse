#!/usr/bin/env python3
"""Friday Force-Push Excuses (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is agent-native: no human developer blames a subagent for
summarising "absolutely not" into "proceed with enthusiasm". That
mis-summary is the scene every agent user recognises, and the sting
word lands last.
"""

import os
import sys

MAX_CHARS = 200

# Second pass (copywriter 5-pass edit): cut "because"/"on"/the comma,
# let an em dash carry the turn from apology to cause, keep the sting
# word "enthusiasm" last with nothing after it. 119 -> 109 chars.
LINE = (
    "Sorry I force-pushed main Friday — my subagent summarized "
    "your 'absolutely not' as 'proceed with enthusiasm.'"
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
