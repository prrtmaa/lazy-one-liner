# The Funniest Lazy One-Liner

My entry for [The Funniest Lazy One-Liner on make.fun](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7):

![make.fun bounty](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)
![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/prrtmaa/lazy-one-liner/rank.svg)
![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/prrtmaa/lazy-one-liner/reward.svg)

A tiny Python program written for the make.fun bounty "The Funniest Lazy
One-Liner". It writes one short joke about putting things off to
`/output/entry.txt`. The joke compares a to-do list to a long-distance
relationship, which felt like the most honest way to describe being lazy
without trying too hard. Fitting, really.

## Run it

```bash
python3 main.py
```

No dependencies, just Python 3. The entry lands in `/output/entry.txt`.
To write somewhere else while testing, set `OUTPUT_PATH`:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```
