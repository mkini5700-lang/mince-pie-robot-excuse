#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off entry.

The excuse, from the family robot caught with the last mince pie:

    At 7:03 on Christmas morning you unwrapped a newer robot that
    can dance. At 7:04 I ate the last mince pie. One of us had to
    be remembered by lunch.

Winner of a 14-variant blind Swiss tournament (4-0, see
TOURNAMENT.md). Revised after the final in two ways: the original
line never said "Christmas morning", so the moment the brief asks
for was only implied by the unwrapping; and "a robot" became "a
newer robot", which makes the jealousy motive land in one word
instead of leaving the judge to infer why the timestamps matter.
The deadpan one-minute gap and the last-word punchline ("lunch")
are untouched.

Writes the line to entry.txt in the harness output directory:
$ENTRY_OUTPUT if set (a .txt value names the file itself, anything
else is a directory), else $MAKEFUN_OUTPUT_DIR, else /output when
it exists, else the current directory. The write is atomic: temp
file in the same directory, fsync, chmod 0644, os.replace(), then
an fsync of the directory so the rename itself is durable.
Deterministic: no network, no clock, no randomness.
"""

import os
import sys
import tempfile

LINE = (
    "At 7:03 on Christmas morning you unwrapped a newer robot that "
    "can dance. At 7:04 I ate the last mince pie. One of us had to "
    "be remembered by lunch."
)
MAX_CHARS = 160


def resolve_output_path() -> str:
    """Pick entry.txt's location from the harness environment."""
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        if entry_output.endswith(".txt"):
            return entry_output
        return os.path.join(entry_output, "entry.txt")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def fsync_directory(directory: str) -> None:
    """Make the rename durable; harmless where unsupported."""
    try:
        dir_fd = os.open(directory, os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(dir_fd)
    except OSError:
        pass
    finally:
        os.close(dir_fd)


def main() -> int:
    # Gate: one line of 1..160 characters, not only whitespace.
    if not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE or not LINE.strip():
        print(f"line fails gate: {len(LINE)} characters", file=sys.stderr)
        return 1

    path = resolve_output_path()
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)

    fd, tmp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    fsync_directory(directory)

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
