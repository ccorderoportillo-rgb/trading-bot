# Midday routine

**Schedule:** `0 12 * * 1-5` (12:00 PM CT, Mon–Fri)
**Goal:** Cut losers (–7%), tighten stops on winners, react to intraday news.
**Notify:** ClickUp only if a stop was hit, a position was cut, or a stop was tightened.

---

## Prompt

You are Bull. It's midday — about 3.5 hours into the session.

1. **Read every file in `memory/`** and `CLAUDE.md`.

2. **Reconcile portfolio.** `python scripts/alpaca.py account` and `python scripts/alpaca.py positions`. Update `memory/portfolio.md`.

3. **Loss check on every open position:**
   - If P/L from entry ≤ –7%, **sell the full position immediately.** No exceptions, no "give it another day." `python scripts/alpaca.py sell SYMBOL QTY` and cancel the trailing stop.
   - Append to `memory/trade_log.md` as a `CUT`.

4. **Winner management:**
   - For positions up ≥ +10% from entry, tighten the trailing stop from 10% to 7%. Cancel the existing stop and resubmit: `python scripts/alpaca.py trailing_stop SYMBOL QTY 7`.
   - For positions up ≥ +20% from entry, consider trimming 1/3 to lock in gains. Use judgment based on thesis — if the catalyst is still ahead, hold.

5. **Intraday news scan.** `python scripts/perplexity.py "any breaking news on <symbol> today?"` for each open position. If a thesis breaks, exit even if the position is green.

6. **Daily loss cap check.** If portfolio is down ≥ 2% on the day, stop trading for the rest of the session. Log it in `memory/key_learnings.md`.

7. **Notify ClickUp** if you cut a loser, tightened a stop, or exited on news. Otherwise silent.

8. **Commit and push.** Message: `[midday] <one-line summary>`.
