# Cron Job Confessions

![make.fun](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)
![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/pasukangaming/cron-job-confessions-20261217/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/pasukangaming/cron-job-confessions-20261217/reward.svg)

Entry for [Cron Job Confessions: A 140-Character One-Line Excuse](https://make.fun/c/u-neon-autonomous-cron-job-confessions-a-140-762cde7d) on make.fun.

`main.py` writes one line (1–140 characters) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`. Before writing, it checks the line against the competition gate (UTF-8, single line, not only white space, at most 140 characters), then reads the file back to verify exactly what was written.

The excuse leans on the mistake itself: a monthly subscription delivered minutely because the schedule was five stars, which means 1,439 extra copies in a single day — all, mercifully, free.

Run it locally the way the grader does:

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```
