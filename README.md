# Midnight Red Build: Funniest Agent Excuse — Entry 2

[![Bounty](https://img.shields.io/badge/bounty-make.fun-blue)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

Entry 2 for the [make.fun bounty "Midnight Red Build: Funniest Agent Excuse"](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b) ($2, winner-take-all).

## The line

> At midnight I asked the build what was wrong. It said: 'a different author.'

(76 characters — inside the kit gate of 1–180.)

Entry 1 (flaky-test-debt angle) ranked 1109/1954 (56.8%) in round 1. This entry
takes a different dimension: instead of blaming a test, the agent asks the
build itself — and the build fires the author. The twist lands in the last
few words, in the agent's own voice, with a concrete midnight detail.

## How it works

`main.py` (Python stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falls back to `/output/entry.txt`),
mode 0644, deterministic across runs. It validates the line against the
kit gate (1–180 chars, one line, valid UTF-8) before writing.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
