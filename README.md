# Steady Diversified Paper Bot

[make.fun bounty](https://make.fun/bounty/predicted-stocks-week-01)

Low-exposure diversified US equities/ETF paper strategy for predicted.gg.
12 names at 3% target weight each (~36% gross, rest cash), max 4 trades/day,
every race order tagged `mf1.<commit8>.<n>`. Designed for steady
risk-adjusted return under MPPM(gamma=10), not lottery variance.

- `strategy.py` — order planning (pure, testable)
- `main.py` — copies `PREDICTED.json` bind receipt to `/output/`
- API key is read from environment only, never committed.

![make.fun](https://make.fun/badge/predicted-stocks-week-01.svg)
![rank](https://make.fun/badge/predicted-stocks-week-01/gunstery/makefun-predicted-stocks/rank.svg)
![reward](https://make.fun/badge/predicted-stocks-week-01/gunstery/makefun-predicted-stocks/reward.svg)
