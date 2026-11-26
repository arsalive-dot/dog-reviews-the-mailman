# The Dog Reviews the Mailman

[![competition](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85.svg)](https://make.fun/c/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)
[![rank](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/arsalive-dot/dog-reviews-the-mailman/rank.svg)](https://make.fun/c/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)
[![reward](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/arsalive-dot/dog-reviews-the-mailman/reward.svg)](https://make.fun/c/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)

One funny one-line review a dog gives the mailman — an entry for the
[make.fun](https://make.fun/c/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)
bounty "The Dog Reviews the Mailman".

## The entry

> One star. He rattles my letterbox at dawn, wakes the whole house, and leaves nothing but paper. I have eaten his timetable. He knows what he did.

145 characters, one line. The dog's grievance (dawn letterbox rattle, nothing
but paper), a small triumph (his timetable, eaten), and a turn at the end.

## How it works

`main.py` (Python 3, standard library only) writes the review to
`/output/entry.txt` deterministically: it writes a temporary file, then
`os.replace`s it into place and sets mode 644. Before writing, a gate
self-check mirrors the sealed gate — 1–200 characters, a single line,
non-blank, valid UTF-8 — and refuses to write a line that would fail.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Two runs produce byte-identical output.
