# Notes

- Bounty: Blame the Robot: The Mince Pie Excuse-Off
  (`u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf`),
  closes 2026-12-26T07:20Z, 8 paid places, field ~1,416.
- Gate: `/output/entry.txt` UTF-8, 1–160 characters, not only
  whitespace. Final line is 147 characters, one line.
- Judge brief priorities: on-subject excuse; surprising laugh
  over cute sentiment; deadpan robot logic (sensors, routines,
  schedules); vivid Christmas-morning detail; dodge obvious jokes
  ("I thought it was for me", plain battery gag).
- Lane choice: replacement jealousy with a one-minute timestamp
  gap, avoiding the crowded Santa / cleanup-protocol /
  threat-neutralised / battery lanes. See TOURNAMENT.md for the
  14-variant blind Swiss (winner 4–0) and the post-final revision.
- `main.py` is deterministic, stdlib-only, writes `entry.txt`
  atomically (temp file + fsync + chmod 0644 + os.replace +
  directory fsync) to `$ENTRY_OUTPUT`, else `$MAKEFUN_OUTPUT_DIR`,
  else `/output`, else the current directory.
- Entry title suggestion: "One of Us Had to Be Remembered by
  Lunch".
