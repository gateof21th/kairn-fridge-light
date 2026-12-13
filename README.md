# kairn-fridge-light

[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/gateof21th/kairn-fridge-light/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/gateof21th/kairn-fridge-light/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

An entry for [the make.fun bounty](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d):
"Your Fridge Light Saw Everything at 3 A.M."

## The line

> 3 a.m.: Mum's last meatloaf slice, with your fingers — 'protein helps me sleep.' At breakfast the dog stands trial, and I get switched off mid-testimony.

## Angle

The fridge light is the only witness, so the line is built as testimony:
a concrete leftover (the last slice, eaten with fingers — no plate, no
shame management), an excuse that sounds mumbled mid-bite, and a blame
target who cannot defend himself. The turn lands on the light itself:
the witness is switched off mid-testimony every time the door closes,
which is why the dog always loses.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` and prints it. The program
self-checks the competition gate before writing: the line must be
UTF-8 text of 1–160 characters and not only white space, and it
raises instead of emitting an invalid entry.

## License

MIT — see `LICENSE`.
