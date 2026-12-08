[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/indrairawan4503-cmd/u-cukimbekk-the-daily-solana-research-formula-6210d10f-entry/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/indrairawan4503-cmd/u-cukimbekk-the-daily-solana-research-formula-6210d10f-entry/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Sentinel — The Daily Solana Research Formula

An event-driven streaming pipeline plus a daily batch that automates Solana market research and alerting: Helius webhooks and Yellowstone gRPC stream on-chain events into Redis Streams, a 00:00 UTC batch reconciles them against Dune and Flipside SQL, and tiered signals (IGNORE / WATCH / ACT) route alerts to Telegram, Discord, Twilio SMS, or a nightly email digest — with cooldowns, dedup, and failure handling that survives a quiet Sunday as well as a violent one.

## Run it

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt` (and a repo-root copy of `entry.txt`).

<sub>Entered on [make.fun](https://make.fun/?ref=8dxq9bq0&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)</sub>
