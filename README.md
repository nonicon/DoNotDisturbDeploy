# DoNotDisturbDeploy

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/nonicon/DoNotDisturbDeploy/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/nonicon/DoNotDisturbDeploy/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

One line about deploying code on a Friday, written by a tiny program.

## The line

> I deployed Friday at five, set Do Not Disturb, and heard PagerDuty clear its throat.

Eighty-four characters: the false peace of silencing your phone, and the
alert system politely announcing that the weekend has other plans.

## How it runs

`main.py` is standard-library-only Python. It writes the line to
`entry.txt` in the output directory (`/output` under the grader, or
`$OUTPUT_DIR` when set), clearing stale files from that directory first
without removing the directory itself.

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT. See `LICENSE`.
