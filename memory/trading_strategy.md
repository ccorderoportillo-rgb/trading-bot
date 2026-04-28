# Trading Strategy

## North star

Beat SPY (S&P 500 ETF) over rolling 12-month windows by 3%+ on a risk-adjusted basis.

## Universe

- US-listed equities only
- Market cap > $2B (no micro/small caps)
- Average daily volume > 1M shares (liquidity matters)
- No options, futures, crypto, leveraged ETFs, or inverse ETFs

## Edge sources (in priority order)

1. **Earnings catalysts.** Buy ahead of high-conviction beats with sentiment tailwind. Sell into the print or shortly after.
2. **Sector rotation.** When macro signals (rates, oil, USD) shift, rotate sector weights ahead of consensus.
3. **Idiosyncratic news.** Management changes, regulatory wins, contract announcements with material revenue impact.
4. **Mean reversion on quality.** Quality names (high ROIC, low debt) that sell off >15% on non-fundamental news.

## Buy signals

- Forward P/E < sector median AND revenue growth > sector median
- Catalyst within next 60 days with clear path to upside
- Positive sentiment shift in news (use Perplexity for sentiment scan)
- Technical: above 50-day MA OR bouncing off 200-day MA on volume
- Insider buying in last 30 days is a plus

## Sell signals

- Hard stop: –7% from entry
- Trailing stop: –10% from peak
- Thesis break: catalyst missed, fundamentals deteriorated, or original reason no longer holds
- Profit target hit (set on entry; typical: +20% to +30%)
- Better idea exists and we're at position cap

## Position sizing

| Conviction | Initial weight | Max weight |
|-----------|----------------|------------|
| High      | 5%             | 8%         |
| Medium    | 3%             | 5%         |
| Low       | Skip           | —          |

## Cash policy

- Default cash floor: 10%
- During elevated VIX (>25): cash floor 25%
- During earnings blackout (none this strategy): n/a

## Trade frequency

- Max 3 new positions opened per calendar week
- No minimum — zero trades is fine

## Benchmark

Track portfolio vs SPY weekly. Both numbers go in `weekly_review.md`.
