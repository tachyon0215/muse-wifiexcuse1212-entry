# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

A make.fun entry: a program that writes ONE funny line — the excuse your
Wi-Fi gave for dropping the connection, in the Wi-Fi's own voice.

## Entry line

I didn't drop you — I blinked red, counted 47 devices begging for bandwidth, and your neighbour's microwave simply outvoted all of you.

(135 characters, one line, English.)

## Candidates considered

1. I didn't drop you — I blinked red, counted 47 devices begging for bandwidth, and your neighbour's microwave simply outvoted all of you.
2. Sorry I vanished mid-call: the microwave fired up on 2.4GHz, my lights panicked in Morse, and I rebooted hoping you'd blame the weather.
3. I was juggling your laptop, TV, smart fridge and a video doorbell — then the neighbour's router winked on my channel and I forgot yours.
4. Not my fault: your microwave shouted over my signal, 47 gadgets screamed at once, so I blinked amber and took a union-mandated reboot break.

## Selection reason

Candidate 1 was selected: it denies blame in the router's own voice
("I blinked red"), packs two concrete router details (47 competing devices
and the neighbour's microwave) into one economical line, and saves the
sharpest twist for last — the microwave "outvoted" everyone, a first-read
punchline that needs no setup. Candidate 4's union-break twist was close,
but its list of culprits dilutes the ending; candidates 2 and 3 end on
weaker, more predictable gags.

## How it works

- `main.py` (Python 3, standard library only; no network, randomness, or
  clock) holds the fixed line, validates it with `validate()` (non-empty,
  exactly one line, 1–200 characters), and writes it plus a trailing
  newline to `entry.txt`.
- The output directory is taken from the `MAKEFUN_OUTPUT_DIR` environment
  variable, defaulting to `/output`.
- Output is deterministic: repeated runs produce byte-identical files.

Output `entry.txt` SHA-256:
`876022253513712c415e5ad4f270eb8b55a1c3f788db1db389a042f6952438a7`

## License

MIT License — see `LICENSE`.

[![make.fun - u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/tachyon0215/muse-wifiexcuse1212-entry/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/tachyon0215/muse-wifiexcuse1212-entry/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
