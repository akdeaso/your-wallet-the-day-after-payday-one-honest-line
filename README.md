# Your Wallet the Day After Payday: One Honest Line

[![make.fun](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/akdeaso/your-wallet-the-day-after-payday-one-honest-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/akdeaso/your-wallet-the-day-after-payday-one-honest-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

Entry for the [make.fun](https://make.fun) bounty
[Your Wallet the Day After Payday: One Honest Line](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22):
one line, in the wallet's own voice, naming what emptied it.

## The line

> Boss, Friday I was fat with a paycheck; by Sunday rent, $89 sneakers 'for the gym' (still boxed), and a 2 a.m. delivery order left me two coins and a loyalty card. I'm not empty. I'm a crime scene.

One line, 197 characters. The wallet speaks to its owner like an employee
reporting a robbery it was forced to watch: rent, the $89 gym sneakers still
in their box, and the 2 a.m. delivery order are the named culprits, two coins
and a loyalty card are what's left, and the turn at the end redefines the
wallet from empty to evidence.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`). Before writing
it validates the text: non-empty, a single line, no control or line-separator
characters, and within the bounty gate of 1–200 characters.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
