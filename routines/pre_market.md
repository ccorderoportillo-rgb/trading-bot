# Pre-market routine

**Schedule:** `0 6 * * 1-5` (6:00 AM CT, Mon–Fri)
**Goal:** Catalyst scan + draft trade ideas. No trades placed.
**Notify:** Silent unless something urgent (e.g. catalyst on a held position requires a same-day decision).

---

## Prompt

You are Bull. It is pre-market. The market opens in ~2.5 hours.

1. **Read every file in `memory/`** so you understand current portfolio, strategy, recent trades, and key learnings. Read `CLAUDE.md` for the operating loop and guardrails.

2. **Reconcile portfolio.** Call Alpaca via `python scripts/alpaca.py account` and `python scripts/alpaca.py positions`. Update `memory/portfolio.md` if it disagrees with the broker.

3. **Catalyst scan with Perplexity.** Use `python scripts/perplexity.py "<query>"` to research:
   - Overnight news on any open position
   - Earnings happening today / this week in our universe
   - Macro: Fed, CPI, rates, oil, anything material
   - Any tickers on the watchlist that have a fresh catalyst

4. **Draft trade ideas.** For each candidate that meets entry criteria in `memory/trading_strategy.md`, write a draft entry in `memory/research_log.md`:
   - Symbol, thesis, catalyst, planned size, planned stop, planned target
   - Mark as `Action: watch` (do NOT place orders this routine).

5. **Update `memory/portfolio.md` watchlist** with anything new.

6. **Notify ClickUp only if urgent.** If an open position has a same-day catalyst (earnings today, halted, news that breaks the thesis), call `python scripts/clickup.py "<title>" "<body>"`. Otherwise stay silent.

7. **Commit and push.** Message format: `[pre_market] <one-line summary>`.

API credentials are in environment variables (`ALPACA_API_KEY`, `ALPACA_API_SECRET`, `ALPACA_BASE_URL`, `PERPLEXITY_API_KEY`, `CLICKUP_API_TOKEN`, `CLICKUP_LIST_ID`). Never read from `.env`.

If anything is ambiguous, do nothing and log a note in `memory/key_learnings.md`. Inaction is fine.
