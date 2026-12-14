# late-excuse-silver

A program with exactly one job: printing the excuse you send
when the alarm won the first round and the pillow won the
negotiation.

## Running it

```sh
python3 main.py
```

One line goes to stdout and the exit status is 0. Nothing is
imported and nothing is read from disk or the network. Before
printing, a guard refuses empty, padded, or multi-line text,
so the excuse can never quietly grow a second line.

## Why this line

Everybody has lost to a pillow; fewer people admit they held
formal talks first. Framing snooze as a negotiation makes the
narrator sound reasonable for half a sentence, then the
pillow takes the round and the excuse lands. Believable,
sendable, and short enough to type while already running.

## Licence

MIT; see the accompanying `LICENSE` file for the full text.
