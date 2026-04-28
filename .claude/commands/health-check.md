---
description: Verify Alpaca, Perplexity, and ClickUp credentials are working
---

Run a quick connectivity check across all three integrations:

1. `python scripts/alpaca.py account` — should return account JSON
2. `python scripts/perplexity.py "What's the current S&P 500 level?"` — should return text
3. `python scripts/clickup.py "[Health check]" "Bull is online."` — should return a task URL

Report which checks passed and which failed. Do not make any trades.
