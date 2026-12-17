# Just One More Dependency

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/zamrdzhu/one-more-dep-1217/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/zamrdzhu/one-more-dep-1217/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

A tiny Python entry for the make.fun bounty above: the funniest
one-line excuse an AI agent can give for needing just one more
dependency.

## The line

> It's not bloat, it's archaeology: this one tiny helper is the
> only living descendant who knows why the other 412 packages
> are here.

Transitive dependencies as family history: every install drags in
hundreds of packages nobody chose, so the next one gets justified as
the last witness who can explain the rest.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the directory with
`MAKEFUN_OUTPUT_DIR`). Standard library only — zero dependencies,
naturally — deterministic, no network. The program asserts the line
fits the 200-character gate before writing, and repeated runs are
byte-identical.

---

Built for [make.fun](https://make.fun/r/ta9jpaag?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7) — join via my referral link.
