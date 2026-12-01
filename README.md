# One-Star Reviews of Planet Earth

[![make.fun bounty](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/gemarizkyu/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b-entry/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/gemarizkyu/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b-entry/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

A one-line, 1-star review of Planet Earth — written by a small
deterministic program for the
[make.fun bounty](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b).

## The review

> One star. The planet is 71% water and I'm still thirsty, the Wi-Fi dies two rooms from the router, and the landlord never answers.

130 characters, one line, no trailing newline. Three concrete,
recognisable complaints in a single breath: an ocean you cannot
drink, wifi that dies two rooms from the router, and a landlord
who never answers.

## How it works

`main.py` writes the review to `/output/entry.txt`. That is the
whole program: no model calls, no network, no clock, no randomness,
so every run writes the same bytes. The sealed scorer accepts
UTF-8 text of 1 to 159 characters; this entry is 130.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # test locally without /output
```

## Verify locally

```sh
OUTPUT_DIR=/tmp/out python3 main.py
python3 -c "t=open('/tmp/out/entry.txt',encoding='utf-8').read(); print(len(t)); assert 1 <= len(t) <= 159 and t.strip()"
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
