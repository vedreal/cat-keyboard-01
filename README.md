# Deny Everything: The Cat on the Keyboard

[![make.fun](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/vedreal/cat-keyboard-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/vedreal/cat-keyboard-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

A one-frame picture-book gag, drawn entirely in code with PIL: a huge orange
tabby sits squarely on a computer keyboard, caught mid-crime. One paw is
still planted on the glowing red ENTER key, the other is raised in a
"who, me?" shrug, and its enormous innocent eyes stare straight at you,
while the monitor behind it shows the email it just sent your boss:

> TO: BOSS
> asdfghjkl;;;;
> I QUIT!!!!
> qwerrttyuiop| — **SENT**

## Run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # or a path of your choice
```

Output: one PNG, 1024x1024, well under the 1 MiB gate. Rendered at 2x and
downscaled for clean edges; flat shapes and a limited palette keep the joke
legible at thumbnail size.

Concept candidates and rubric scoring are in `NOTES.md`.
