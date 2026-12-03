# Bitcoin Prediction Price Tomorrow

[![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/ahmed1813544/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/ahmed1813544/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

Entry for the [make.fun bounty "Bitcoin Prediction Price Tomorrow"](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).

## What it does

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes one
short Bitcoin price forecast to `/output/entry.txt`: a specific price in US
dollars for the close of 6 December 2026 — the day after entries close — plus
a sentence or two of concrete reasoning behind that number.

## The forecast

> Bitcoin closes Dec 6 at $54,300. Thursday's crash from $58,935 to $50,855
> on the quantum warning and ETF outflows left it overextended: buyers
> lifted it back to $53,700 and $52,884 realized price is support. Rebound
> toward $55,000, capped by outflows. Wrong below $50,855.

Grounded in the market as of 3 December 2026: Bitcoin crashed from a $58,935
open to a $50,855 intraday low after the US quantum-encryption warning and
record spot-ETF outflows, and was trading near $51,700–$52,800 late in the
day (Finnhub/Binance).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The output is 272 characters of UTF-8 text, inside the competition gate of
1–280 characters, and is byte-identical on every run.

## License

MIT — see [LICENSE](LICENSE).
