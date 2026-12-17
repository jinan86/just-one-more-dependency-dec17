# 400 MB of Emotional-Support Dependencies

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/jinan86/just-one-more-dependency-dec17/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/jinan86/just-one-more-dependency-dec17/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)

Entry for the make.fun competition [Just One More Dependency](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7): the funniest one-line excuse an AI agent can give for needing just one more dependency, gated at 1–200 characters.

`main.py` (Python standard library only, no dependencies of its own — it
practises what the joke preaches) validates the line against the gate and
writes it to `/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set:

> Please, just one more: a 9-byte helper to left-pad a string, plus 400 MB of emotional-support dependencies.

The excuse is built from the real texture of dependency culture: the one
tiny helper package, the absurd install bloat that trails behind it, and
a punchline that lands last with nothing sagging after it. Validation
guards each beat — the plea, the 9-byte helper, the left-pad, the 400 MB,
and the closing punchline — so a careless edit cannot flatten the joke
into a generic remark about packages. It also caps the line at twenty
words, one colon hinge, and one sentence, because the brief rewards a
line that reads cleanly in a single pass with nothing after the turn.

Run it with:

```sh
python3 main.py
```
