# Strategy — Bitcoin Price Tomorrow: One Number, One Reason

Target (judge brief, kit RULES.txt): one exact Bitcoin price in USD for the
Binance BTC/USDT daily close at 00:00 UTC on the day after the entry
deadline — the 6 December daily close at midnight UTC — plus one sentence
of reasoning. The judge (z-ai/glm-5.3-flash) compares entries pairwise on,
in order: (1) one exact price for that close plus reasoning, (2) one
unambiguous number with no ranges, several prices or conditional ladders,
(3) concrete level/catalyst/flow/pattern that could plausibly produce the
price, (4) readable in about five seconds with no hedging, (5) short.

## Winning structure, and how this entry beats it

The field's dominant structure is "flush-bounce": a number near the
post-crash base plus a liquidation-flush sentence. It is the right family,
but most executions leak points: a second price for the support level
(fails criterion 2), a vague "tomorrow" instead of the judged close, a
round number with generic momentum wording, or a number far from the live
tape. This entry keeps the family and removes every leak:

- Exactly one numeral in the whole text — the call itself. The level is
  named in words ("Friday's breakdown shelf"), never as a second price.
- The judged target is named verbatim: "BTC/USDT closes at ... at
  midnight UTC" — the Binance daily close the brief specifies.
- The reasoning carries four verifiable facts, not sentiment: the crash
  was futures-led forced selling (about $8.3B net futures selling vs
  about $349M spot, CoinDesk/CoinGlass), spot barely sold, no spot ETF
  flow print lands until Monday's US open (weekend), and today's intraday
  low is higher than Saturday's capitulation low. Short covering is the
  flow that turns those facts into the stated drift.
- Two sentences, 229 characters, price first: readable in five seconds.

## The number

Binance BTCUSDT tape at build time (6 Dec, ~07:00 UTC): spot $43,584,
session VWAP $43,806, day high $44,587, day low $42,939 against Saturday's
$40,833 capitulation low. Forecast = spot + 0.6 x (VWAP - spot)
+ 0.35 x (day high - spot) = $44,068, rounded to $44,070 at build time. That is a
+1.1% drift: about 0.45 of a Sunday-scaled 17-hour sigma, i.e. an
ordinary short-covering drift, not a squeeze call. Sunday volume is
running at roughly a tenth of the flush hours, which argues for drift,
not a vertical move, and the breakdown shelf above caps it.

## Price sensitivity

High: the judged close is only hours after the deadline. Refresh rule:
if spot has moved $400 or more from $43,584 by submit time, set the call
to spot + $485, rounded to the nearest $5, keep the reasoning sentence,
re-run, and re-commit before submitting.

## Submit-time refresh (21:02 WIB, 6 Dec)

Binance BTCUSDT spot at submit window: $45,998 (data-api.binance.vision,
14:02Z). Move from build spot $43,584 is +$2,414 (>= $400), so the refresh
rule fires: call = spot + 485 = $46,483, rounded to the nearest $5 =
**$46,485**. Reasoning sentence unchanged: the futures-led cascade is spent,
spot barely sold, no ETF print until Monday, short covering drifts price off
the higher low. The +$485 drift is ~0.45 Sunday-sigma from the live tape.
