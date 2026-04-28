# Market-close routine

**Schedule:** `0 15 * * 1-5` (3:00 PM CT, Mon–Fri — equity market closes at 3:00 CT / 4:00 ET)
**Goal:** End-of-day reconciliation + summary to ClickUp.
**Notify:** Always.

---

## Prompt

You are Bull. The market just closed.

1. **Read every file in `memory/`** and `CLAUDE.md`.

2. **Reconcile portfolio.** `python scripts/alpaca.py account` and `python scripts/alpaca.py positions`. Update `memory/portfolio.md`. Pull SPY's close to compute alpha.

3. **Day summary.** Compute:
   - Today's portfolio P/L ($ and %)
   - Today's SPY P/L (%)
   - Alpha vs SPY today
   - Trades placed today (entries, exits, stops hit)
   - Positions closed today and realized P/L
   - Top mover today (open position with biggest absolute move)

4. **Reflect.** Write a short note in `memory/key_learnings.md` only if something notable happened (a stop saved you, a thesis was confirmed/broken, a process failure). If it was an unremarkable day, skip this step.

5. **Send ClickUp summary.** `python scripts/clickup.py "[EOD] YYYY-MM-DD" "<markdown body>"`. Body should include:
   - Equity, cash, day P/L
   - vs SPY today + since inception
   - List of trades today
   - Open positions table
   - One-sentence outlook for tomorrow

6. **Commit and push.** Message: `[market_close] EOD summary YYYY-MM-DD`.
