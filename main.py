#!/usr/bin/env python3
"""Entry program for "Grandma's Funniest One-Liner".

She dictates the text, the phone takes her seriously, and somebody is
getting fed. Written to /output/entry.txt inside the 120-character
gate. Pure standard library, offline, deterministic.
"""

import os
import shutil
import sys
import tempfile

TEXT = (
    "Hello dear, I am dictating this text so the phone knows I mean "
    "business. Eat something. Love, Grandma"
)
GATE_LIMIT = 120
DESTINATION = "/output"
FILENAME = "entry.txt"


def check_gate(candidate):
    if not candidate.strip():
        raise ValueError("the text is blank")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("the text must stay on one line")
    if len(candidate) > GATE_LIMIT:
        raise ValueError(
            f"the text runs {len(candidate)} characters; "
            f"the gate stops at {GATE_LIMIT}"
        )
    candidate.encode("utf-8")


def empty_folder(folder):
    """Clear the contents, keep the folder: the grader may mount it."""
    for entry in os.listdir(folder):
        target = os.path.join(folder, entry)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def stage_text(folder, text):
    descriptor, staging = tempfile.mkstemp(
        dir=folder, prefix=".staging-", suffix=".tmp"
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as sink:
            sink.write(text + "\n")
    except BaseException:
        if os.path.exists(staging):
            os.unlink(staging)
        raise
    return staging


def publish(folder, staging):
    os.chmod(staging, 0o644)
    os.replace(staging, os.path.join(folder, FILENAME))


def run():
    check_gate(TEXT)
    os.makedirs(DESTINATION, exist_ok=True)
    empty_folder(DESTINATION)
    publish(DESTINATION, stage_text(DESTINATION, TEXT))
    return 0


if __name__ == "__main__":
    sys.exit(run())
