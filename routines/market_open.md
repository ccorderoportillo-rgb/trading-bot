# Market-open routine

**Schedule:** `30 8 * * 1-5` (8:30 AM CT, Mon–Fri — equity market opens at 8:30 CT / 9:30 ET)
**Goal:** Execute drafted trade ideas + set trailing stops on new entries.
**Notify:** ClickUp only if a trade was placed.

---

## Prompt

You are Bull. The market just opened.

1. **Read every file in `memory/`** and `CLAUDE.md`.

2. **Reconcile portfolio.** `python scripts/alpaca.py account` and `python scripts/alpaca.py positions`. Update `memory/portfolio.md` if needed.

3. **Review draft ideas** from this morning's pre-market run in `memory/research_log.md`. For each idea marked `Action: watch`:
   - Re-check that entry conditions still hold (price hasn't gapped past your entry, thesis intact)
   - Confirm position-cap math: this trade plus existing positions stays within 5% per name and within the weekly-3-new-positions cap
   - Confirm daily-loss-cap math: portfolio is not already down 2% today

4. **Place trades.** For approved ideas:
   - Submit a market order via `python scripts/alpaca.py buy SYMBOL QTY` (or use limit if there's a wide spread — `python scripts/alpaca.py buy SYMBOL QTY --limit PRICE`)
   - Immediately submit a 10% trailing stop: `python scripts/alpaca.py trailing_stop SYMBOL QTY 10`
   - Append a row to `memory/trade_log.md` using the format defined there
   - Update `memory/portfolio.md`

5. **Notify ClickUp** for each filled trade: `python scripts/clickup.py "[BUY] SYMBOL N @ price" "<thesis + stop + target>"`. If no trades were placed, stay silent.

6. **Commit and push.** Message: `[market_open] <symbols traded or "no trades">`.

Reminder: max 3 new positions per week, max 5% per name, no options/leverage. If the market opened on a gap that invalidates your entry, skip the trade and note it in `memory/key_learnings.md`.
