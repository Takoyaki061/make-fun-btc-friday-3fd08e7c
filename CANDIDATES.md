# Candidates — Bitcoin Next Friday: One Number, One Reason

## Market snapshot used
- Date checked: Sunday, 2026-12-13 (finance search, ~03:14 UTC snapshot).
- BTC spot used: **$48,044.34** (Binance BTC/USDT via Finnhub, 2026-12-13 03:14:33 UTC; other snapshots that morning clustered $47,590-$48,026).
- Context: +1.31% on the day, about +10% over 7 days, about -29% over 1 month; Dec 10 intraday low $46,693, Dec 12 close $48,167; Crypto Fear & Greed 7 (extreme fear); Q4 long liquidations reported above $10B; CFTC futures positioning net short as of early December.
- Target date: Friday, 2026-12-18.
- Move logic: $50,450 is +5.0% from $48,044 spot over five days — a short-covering squeeze through the $50k magnet, sized below the prior week's +10% rebound so it reads as continuation, not a chase.

## DeepSeek brainstorm (3 calls, brutal mode)
Call 1 generated 8 candidates; call 2 (after one HTTP 429 retry) critique-picked
net-short covering over expiry-pin/thin-ask-only reasons, because CFTC net-short
positioning is a hard, dated fact already losing into a +10% week at Fear & Greed 7;
call 3 sharpened 5 final variants and picked the $50,450 line. Expiry/max-pain
candidates were dropped: the Dec 18 expiry claim was not verified, and pinning
needs dealer gamma that flushed positioning argues against.

## Candidate lines (8+)
1. BTC Fri Dec 18: $45,600 — CME quarterly expiry max-pain pins spot after $10B Q4 long liquidations. (dropped: unverified expiry, bearish vs positioning)
2. BTC Fri Dec 18: $46,250 — CFTC early-Dec net shorts cover into expiry, defending the $46,693 crash low. (number contradicts its own reason)
3. BTC Fri Dec 18: $47,100 — Dec 18 quarterly options gamma pins price near $47.1k as extreme fear slows sellers. (unverified catalyst)
4. BTC Fri Dec 18: $47,650 — Thin post-liquidation book lets dip-buyers hold $47.5k into the quarterly futures roll. (no positioning driver)
5. BTC Fri Dec 18: $48,500 — Seven-day +10% rebound stalls at spot as CME quarterly roll absorbs longs. (stall call, weak signal)
6. BTC Fri Dec 18: $49,200 — CFTC net-short futures unwind adds bid into Dec 18 quarterly settlement. (close; expiry unverified)
7. BTC Fri Dec 18: $50,100 — Short covering into Dec 18 CME expiry after the $46,693 crash low holds. (close; expiry unverified)
8. BTC Fri Dec 18: $50,700 — Quarterly expiry squeeze exhausts near $50.7k as early-Dec CFTC shorts close. (aggressive)
9. BTC $49,800 on Friday Dec 18 2026; Dec 13 spot $48,044, +10% wk; CFTC net shorts cover into thin post-liquidation asks; FearGreed 7.
10. BTC $50,450 on Friday Dec 18 2026; spot $48,044 Dec 13 (+10% wk); CFTC net shorts covering into thin post-liquidation asks; FearGreed 7.

## Pick
Sharpened #10: one exact dated number, one causal chain a trader can check —
net shorts must buy back, asks are thin because $10B of longs already flushed,
and extreme fear (7) says the covering has not happened yet. Plain English,
no range, no hype, under the 160-character gate.

Final line (in main.py):
BTC $50,450 on Friday, Dec 18, 2026: CFTC net shorts cover into thin asks after $10B of Q4 long liquidations flushed sellers, Fear & Greed at 7.
