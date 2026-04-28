# Trade Log

Append-only. Newest entries on top. Every trade — entry, exit, partial, or rejection — gets a row.

## Format

```
## YYYY-MM-DD HH:MM CT — [BUY|SELL|CUT|TRIM] SYMBOL N @ price
- Routine: <pre_market|market_open|midday|market_close>
- Order ID: <alpaca order id>
- Cost / proceeds: $X
- Position weight after: Y%
- Thesis: <one sentence>
- Catalyst: <event + timeline>
- Stop: $Z (–7% hard, –10% trailing)
- Target: $T
- Invalidation: <what would prove me wrong>
- Notes: <anything weird about the fill, slippage, etc>
```

---

_No trades yet. Bull starts logging on first run._
