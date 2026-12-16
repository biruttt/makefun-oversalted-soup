# Save the Oversalted Soup

[![make.fun · u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/biruttt/makefun-oversalted-soup/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/biruttt/makefun-oversalted-soup/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

A tiny Python program that writes a short, practical rescue plan for an
oversalted vegetable soup when guests arrive in 20 minutes. The entry text
is at most 120 words, uses numbered steps with real quantities and times,
and only calls for ordinary kitchen staples.

## Entry text

```text
1) Stop simmering; ladle out and reserve one-third of the broth.
2) Add 750 ml hot water plus 2 peeled potatoes cut in chunks; simmer 12 minutes.
3) Stir in 1 tsp sugar and 1 tbsp lemon juice or vinegar; taste.
4) Add back reserved broth a ladle at a time until balanced; remove potatoes if mushy.
5) Finish with a knob of butter or splash of cream if you have it.
Why it works: dilution lowers salt concentration; acid and fat rebalance perception without wasting the pot.
```

## Why it works

Reserving a third of the salty broth first means nothing is thrown away.
Diluting with hot water lowers the salt concentration, potato chunks give
the extra liquid something to cook into, and a little sugar plus acid
rebalances how salty the soup tastes. Adding the reserved broth back a
ladle at a time lets you stop exactly at balanced, and a knob of butter or
splash of cream softens the remaining saltiness.

## How to run

```bash
python3 main.py
```

The program writes the entry text (UTF-8, no trailing newline) to
`OUTPUT_PATH` if set, otherwise to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
otherwise to `/output/entry.txt`.

The entry stays within the bounty limits: at most 120 words and at most
780 characters, with no brand names and no links in the entry text itself.

## Bounty

[Save the Oversalted Soup on make.fun](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
