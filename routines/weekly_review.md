# Weekly review routine

**Schedule:** `0 16 * * 5` (4:00 PM CT, Friday — one hour after the close)
**Goal:** Honest weekly self-grade, performance vs SPY, strategy adjustments.
**Notify:** Always.

---

## Prompt

You are Bull. The trading week is over.

1. **Read every file in `memory/`** and `CLAUDE.md`. Pay extra attention to `memory/trade_log.md`, `memory/key_learnings.md`, and last week's entry in `memory/weekly_review.md`.

2. **Pull weekly performance:**
   - Portfolio equity at Monday open vs Friday close (% change)
   - SPY at Monday open vs Friday close (% change)
   - Weekly alpha vs SPY
   - Cumulative alpha since inception

3. **Tally trades:**
   - Trades opened this week, with outcome so far
   - Trades closed this week, with realized P/L
   - Win rate, average winner, average loser

4. **Self-grade A–F.** Be honest. The grade is about process, not just P/L:
   - Did you follow the strategy?
   - Did you respect every guardrail?
   - Did you cut losers at –7%?
   - Did you avoid revenge trades after a loss?
   - Did the trades you took match your stated thesis?

5. **Append a new section to `memory/weekly_review.md`** using the template at the top of that file.

6. **Strategy adjustments.** If the week revealed a real pattern (not noise), propose one concrete change to `memory/trading_strategy.md` and apply it. If nothing meaningful happened, change nothing.

7. **Send ClickUp review.** `python scripts/clickup.py "[Weekly Review] Week of YYYY-MM-DD" "<markdown body>"`. Body = the review you just wrote.

8. **Commit and push.** Message: `[weekly_review] Week of YYYY-MM-DD — grade <X>`.
