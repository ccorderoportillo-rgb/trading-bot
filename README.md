# Bull — 24/7 AI Trading Bot

A Claude Code project that runs as scheduled cloud routines to research markets, place trades via Alpaca, journal results, and send daily summaries to ClickUp.

**Goal:** Beat the S&P 500 over the long term using a fundamentals-driven swing strategy.

## Architecture

Bull is a stateless Claude Code agent that wakes up on a schedule (cloud routines), reads memory files, performs its job (research, trade, log), and writes back its findings before exiting. Persistence comes from files committed back to this repo.

```
trading-bot/
├── CLAUDE.md                # Bull's persona and operating rules
├── memory/                  # Persistent state across runs
│   ├── agent_instructions.md
│   ├── trading_strategy.md
│   ├── portfolio.md
│   ├── trade_log.md
│   ├── research_log.md
│   ├── weekly_review.md
│   └── key_learnings.md
├── routines/                # Prompts for each scheduled run
│   ├── pre_market.md        # 6:00 AM CT, M–F
│   ├── market_open.md       # 8:30 AM CT, M–F
│   ├── midday.md            # 12:00 PM CT, M–F
│   ├── market_close.md      # 3:00 PM CT, M–F
│   └── weekly_review.md     # 4:00 PM CT, Fri
├── scripts/                 # Python helpers (Alpaca, Perplexity, ClickUp)
└── .claude/                 # Slash commands and settings
```

## Setup

1. **Get API keys**
   - Alpaca: https://alpaca.markets (paper or live trading)
   - Perplexity: https://www.perplexity.ai/settings/api
   - ClickUp: Settings → Apps → API Token

2. **Configure cloud environment** in Claude Desktop → Routines → Environments. Add a `trading` environment with full network access and these env vars:
   - `ALPACA_API_KEY`
   - `ALPACA_API_SECRET`
   - `ALPACA_BASE_URL` (e.g. `https://paper-api.alpaca.markets`)
   - `PERPLEXITY_API_KEY`
   - `CLICKUP_API_TOKEN`
   - `CLICKUP_LIST_ID`

3. **Create routines** in Claude Desktop pointing at this repo. One routine per file in `routines/`. Set each to remote, environment `trading`, model `claude-opus-4-7`. Enable "Allow unrestricted branch pushes" so Bull can commit memory updates back to `main`.

4. **Test** by manually triggering each routine before letting it run on schedule.

## Guardrails

- Paper trading by default — flip `ALPACA_BASE_URL` to live only when comfortable
- Max 5% of portfolio per position
- Daily loss cap: 2% of portfolio
- Max 3 new positions per week
- No options, no leverage, no crypto
- 10% trailing stops on entry; cut at –7%; tighten on winners

## Disclaimer

This is an experiment, not financial advice. Use paper trading until you're comfortable, and don't risk more than you can afford to lose.
