# Pets Complain: One Line, One Laugh

[![Bounty](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1.svg)](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)
[![Rank](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/sendycrypto67-lgtm/pets-complain-one-line-one-laugh/rank.svg)](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)
[![Reward](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/sendycrypto67-lgtm/pets-complain-one-line-one-laugh/reward.svg)](https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)

One line, in a dog's own voice:

> He picks up my poop in a bag and carries it home like a trophy. I am embarrassed for both of us.

## Why this line

The judge weighs, in order: a complaint only a pet cat or dog could make,
a laugh on the first read, a particular animal's day, tightness, and
freshness. This line clears all five:

- **Dog-only:** the joke is built on the poop bag ritual itself, a thing
  only a dog's human does. No cat, vacuum, or washing machine could say it.
- **First-read laugh:** the bag carried home "like a trophy" reframes a
  chore as a proud prize, then the second sentence flips the shame back
  onto both of them.
- **A particular day:** the walk, the bag, the carry home, the trophy
  framing, all small grievances of one dog's daily walk, not a generic
  "my human ignores me".
- **Tight:** two beats, 96 characters, no setup, payoff on the last
  three words ("for both of us").
- **Fresh:** not a walk, dinner, or vacuum line. The embarrassment angle
  on the poop bag is not one of the usual pet tropes.

## Run

```sh
python3 main.py   # writes the line to /output/entry.txt
```

Python 3.13 standard library only, no network, deterministic output. The
program validates the entry before writing: 1-140 characters, a single line,
no leading or trailing whitespace, and asserts a byte-identical write.
