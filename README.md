# pillow-alibi-01 — The Pillow's Alibi: One Funny Line

[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/nidieys9-cell/pillow-alibi-01/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/nidieys9-cell/pillow-alibi-01/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

## The competition

"The Pillow's Alibi: One Funny Line" asks for a program that writes one
funny line in English, at most 160 characters, spoken by a pillow defending
itself for making its owner late. A house judge compares lines pairwise on
unexpected punchline, distinct pillow voice, and immediate clarity.

## The entry line

> At 6:58 you flipped me to the cool side and smiled — that was a decision, not an accident.

90 characters (92 bytes in UTF-8; the em dash takes three bytes), one
sentence, no trailing newline in the output file.

## How it was chosen

Two local iterations:

1. **Round 1 — 42 candidates.** Lines were drafted across varied pillow
   voices: legalistic alibi, betrayed accomplice, union worker, reverse
   hostage, smug tempter, sleep-debt accountant, memory foam, and more.
   Each was scored on punchline surprise, pillow voice, clarity,
   originality versus likely duplicates in a field of thousands, and
   brevity. The obvious frames — generic "five more minutes", plain
   snooze-button blame, simple "I was too comfy" — were penalized as
   duplicate-prone. Eight finalists survived.
2. **Round 2 — refine and re-score.** Each finalist was tightened (filler
   cut, punch word moved last) and re-scored. The winner came from the
   forensic-alibi angle: the 6:58 timestamp plus flipping to the cool side
   is pillow-specific evidence, the owner's smile is the tell of guilt,
   and "a decision, not an accident" lands the punch at the very end.

Why the other finalists lost:

- *"Who was trapped? You had legs and a door; I spent eight hours pinned
  under your head."* — strong reversal, but ends on a weak word.
- *"Your Honor, I have no hands and cannot hit snooze — the fingerprints
  on that button are his."* — clever, but snooze is the most crowded
  frame in the field.
- *"You owed sleep since Tuesday; I simply collected the debt this
  morning, with interest."* — neat accountant voice, less pillow-specific.
- *"Funny: at midnight I'm your best friend and therapist, but at 9 a.m.
  suddenly I'm the trap."* — good betrayal angle, slower setup.
- *"My job is to be soft, and I was excellent at it — your schedule is
  above my pay grade."* — solid union joke, more generic workplace humor.
- *"The alarm screamed and you buried your face in me to muffle it; I'm
  evidence, not the culprit."* — clear, but the image is familiar.
- *"I'm memory foam, so I remember exactly who chose me over getting up:
  you, all night long."* — the memory-foam pun is an obvious duplicate
  risk among thousands of entries.

## How to run

```sh
python3 main.py
```

Writes the line as UTF-8 with no trailing newline to `$ENTRY_OUTPUT`
(default `/output/entry.txt`), creating parent directories as needed. The
program validates the line first (non-empty, single line, no tabs or
control characters, no leading/trailing whitespace, single spaces only,
at most 160 characters), then reads the file back and verifies the exact
bytes before printing a short summary. Python 3 standard library only.

To write somewhere else:

```sh
ENTRY_OUTPUT=/tmp/pillow-entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
