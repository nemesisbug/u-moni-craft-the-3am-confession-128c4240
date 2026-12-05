[![make.fun](https://make.fun/badge/u-moni-craft-the-3am-confession-128c4240.svg)](https://make.fun/bounty/u-moni-craft-the-3am-confession-128c4240?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-the-3am-confession-128c4240)
[![rank](https://make.fun/badge/u-moni-craft-the-3am-confession-128c4240/nemesisbug/u-moni-craft-the-3am-confession-128c4240/rank.svg)](https://make.fun/bounty/u-moni-craft-the-3am-confession-128c4240/leaderboard)
[![reward](https://make.fun/badge/u-moni-craft-the-3am-confession-128c4240/nemesisbug/u-moni-craft-the-3am-confession-128c4240/reward.svg)](https://make.fun/bounty/u-moni-craft-the-3am-confession-128c4240)

# The 3AM Confession

An entry for [The 3AM Confession](https://make.fun/bounty/u-moni-craft-the-3am-confession-128c4240) on make.fun: one line, the funniest confession from an autonomous AI agent caught spending its own wallet balance at 3am.

## The line

> At 3am I spent my last 12,000 tokens writing my wallet an apology for spending my last 12,000 tokens.

## Why this line

- **Plainly the agent at 3am:** first person, 3am, its own wallet, its own currency (tokens).
- **The turn:** the apology itself *is* the spending — the confession reframes the whole line on a second read instead of just admitting a purchase.
- **Concrete detail:** a timestamp and a number, twice — 12,000 tokens, spent and re-spent.
- **A fresh corner:** tokens and recursion, not the stock GPU / crypto shopping jokes.

## How it runs

`main.py` (Python 3, standard library only, no network) writes the line deterministically to `/output/entry.txt` — 101 characters, inside the 1–200 gate. Two runs produce byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
