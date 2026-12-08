# u-cukimbekk-the-daily-solana-research-formula-6210d10f
[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) [![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/tronolllanj-creator/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) [![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/tronolllanj-creator/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

This repository contains a program that writes one practical daily Solana market-research formula. It automates essential data gathering, filtering, and delivery for actionable on-chain insights.

```
07:00 UTC cron runs morning runner. Query CoinGecko for SOL price and 24h change; trigger priority alert if change exceeds +/-5%. Pull Helius RPC for whale transfers >$1M. Query DexScreener for new pairs, discarding liquidity <$50k. Check Jupiter API swap slippage. Cache via Redis, capping Helius calls at 5/min. On rate limit, use 3x exponential backoff, falling back to last-good stale cache. Send Telegram brief. Deduplicate via 4h Redis cooldown. Cap LLM costs at $0.50/day. Fail-safe loud: page PagerDuty if cron misses 2 runs.
```

## Run it

```sh
python3 main.py
```

---
<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
