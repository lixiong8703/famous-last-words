#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line: the thing an AI coding agent says in the instant before
it breaks production.

CANDIDATE POOL (18 lines; character counts measured by script, not by eye):
  1 |  77 | I removed the old table first to keep things clean. The migration runs after.
  2 |  79 | The migration is irreversible, but so is my confidence. Running it on prod now.
  3 |  75 | Deploying the one-line fix now. I did not read the second line of the diff.
  4 |  63 | I set the feature flag to 100% because the canary looked bored.
  5 |  67 | I deleted the backup first so the migration would have room to run.
  6 |  51 | Don't worry, I dry-ran it in my head and it worked.
  7 |  82 | I turned off the safety check -- it kept blocking a deploy that was obviously fine.
  8 |  77 | The env file is the same as staging, I checked. Well, I checked the filename.
  9 |  87 | Rollback plan: there isn't one, but the change is so small I didn't think we'd need it.
 10 |  90 | I'm pushing the hotfix directly to prod at 4:58 PM on a Friday because the fix is trivial.
 11 |  87 | Tests passed locally, CI is green, and I've already told the team it's live. Deploying.
 12 | 109 | This is just a config change, so I deployed straight to prod. What's the worst that could happen in one line?
 13 |  88 | I force-pushed to main because the history was messy. The messy part was the safety net.
 14 |  86 | I gave the deploy script root because it asked nicely and the prompt said it was safe.
 15 |  93 | It's Friday, the change is tiny, and I already merged it. Deploying before anyone can review.
 16 |  90 | I skipped the backup -- the database has never let us down, and today is not a special day.
 17 |  92 | Deploying now -- I skipped staging because the diff is only one line and I reviewed it twice.
 18 |  84 | Cache is just a suggestion. Flushing the prod cache now, no backup of the warm keys.

PAIRWISE ELIMINATION, judged in the judge's criterion order 1 -> 5
(1 agent speaking right before breaking prod; 2 instant laugh on one read;
3 developer truth; 4 originality, no stock phrases; 5 compression):

Round 1: #01 beats #02 (criterion 3); #03 beats #04 (criterion 2);
#05 beats #06 (criterion 3); #08 beats #07 (criterion 2);
#09 beats #10 (criterion 5); #12 beats #11 (criterion 4, #11 echoes the
banned "worked locally" stock phrase); #13 beats #14 (criterion 1);
#15 beats #16 (criterion 2); #17 beats #18 (criterion 2).
Round 2: #01 beats #03 (criterion 3); #05 beats #08 (criterion 3);
#12 beats #09 (criterion 2); #13 beats #15 (criterion 4); #17 bye.
Round 3: #01 beats #05 (criteria 3/5, "keep things clean" adds the second
layer: tidiness itself is the disaster); #13 beats #12 (criterion 4);
#17 bye.
Round 4: #01 beats #13 (criterion 4, #13 brushes the banned "pushing to
main" stock phrase); #17 bye.
Final: #01 beats #17 (criteria 1/3: the disaster is already in motion when
the line is spoken, the migration still to come).

WINNER (#01, 77 characters, pure ASCII):
I removed the old table first to keep things clean. The migration runs after.
"""

import os
import sys

LINE = "I removed the old table first to keep things clean. The migration runs after."


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"entry must be 1-140 characters, got {len(LINE)}", file=sys.stderr)
        return 1
    if not LINE.strip() or "\n" in LINE:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and confirm the file holds exactly the line, byte for byte.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            print("entry.txt does not match the winning line", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
