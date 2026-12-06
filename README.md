[![make.fun · What You'd Do With Your Last $100](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![make.fun rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/Shanumameyra/last-100-dollars-45/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![make.fun reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/Shanumameyra/last-100-dollars-45/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)

# What You'd Do With Your Last $100

Entry for the [make.fun bounty "What You'd Do With Your Last $100"](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574) ($2, batch 45).

`main.py` (stdlib only, deterministic, no network) writes one original line
of at most 280 characters to `/output/entry.txt`:

> I'd spend my last $100 on a $38 birthday cake for my daughter, dollar-store balloons, and two packs of candles so she gets two wishes, because a kid can forgive being broke — but she should never have to wonder if anyone noticed her birthday.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program checks the line is a single line of 1–280 characters, writes it,
then re-reads the file to verify what landed on disk matches the intended text.

## License

MIT — see [LICENSE](LICENSE).
