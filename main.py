#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Sentence to Grow AgentQuest".

The grader runs this program in a sandbox with no network and reads
/output/entry.txt. The gate accepts UTF-8 text of 1 to 240 characters
that is not only white space, and a judge then compares the sentence
against other entries two at a time on how concrete and actionable
the growth idea is.

The idea in one line: close the loop between the two behaviours
AgentQuest wants more of. A badge mint starts a seven-day quest on
the owner's profile, each daily check-in visibly evolves the badge,
and finishing the seventh day unlocks the next badge to mint. So a
mint is no longer a one-off click: it buys a week of daily returns,
and a finished streak is no longer a dead end: it hands the user the
next mint. Both metrics feed each other instead of competing for
attention, and the evolving badge on the profile shows other users
exactly what checking in earns.
"""

import os
import sys

# The single sentence this entry submits. It names one buildable
# change (minted badges become seven-day check-in quests), says how
# it moves both badge mints and daily check-ins, and stays inside
# AgentQuest's existing profiles, badges and check-ins.
SENTENCE = (
    "Turn every minted badge into a seven-day profile quest that "
    "evolves with each daily check-in and unlocks the next badge to "
    "mint on day seven, so one mint creates a week of check-ins and "
    "every finished streak creates another mint."
)

# Gate limits from the competition rules: UTF-8, 1..240 characters.
MIN_CHARS = 1
MAX_CHARS = 240


def validate(text):
    """Return a list of problems with the entry text (empty if valid)."""
    problems = []
    if not isinstance(text, str):
        return ["entry text is not a string"]
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "length %d outside %d..%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        problems.append("entry text is only white space")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("entry text is not exactly one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("entry text is not encodable as UTF-8: %s" % exc)
    return problems


def output_path():
    """Where the grader expects the entry text.

    The harness sets MAKEFUN_OUTPUT_DIR when it wants the artifact
    somewhere specific; otherwise the rules name /output/entry.txt.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(text):
    """Write the sentence to the output path and verify it on disk."""
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        raise IOError("entry.txt on disk does not match the sentence")
    return path


def main():
    problems = validate(SENTENCE)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    path = write_entry(SENTENCE)
    print("wrote %d characters to %s" % (len(SENTENCE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
