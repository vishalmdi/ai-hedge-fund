# Investment Committee Workflow

The AI Hedge Fund uses a 4-step committee pattern. Each step is a separate skill invocation. The system works on Claude Code (slash commands) and Claude Web (uploaded .skill files).

---

## The 4-Step Pattern

### Step 1 — Convene the Investors

Run 2 to 13 investor skills on the same stock. Each produces a structured signal (see `references/signal-format.md`).

```
/warren-buffett   → Signal: Bearish  · Confidence: 65
/cathie-wood      → Signal: Bullish  · Confidence: 80
/ben-graham       → Signal: Bearish  · Confidence: 90
```

You choose which investors to include. More investors = more perspectives but more tokens. A 3–5 investor committee is a good starting point.

---

### Step 2 — Synthesize with the Portfolio Manager

Run `/portfolio-manager` after collecting investor signals. It:

1. Maps signals to numeric values: **Bullish = +1, Neutral = 0, Bearish = −1**
2. Computes the **confidence-weighted consensus score**:

```
Weighted signal = Σ(signal × confidence) / Σ(confidence)
```

**Example (Zomato):**
```
(−1×65) + (1×80) + (−1×90) + (1×55) + (0×40)  =  −20
65 + 80 + 90 + 55 + 40                          =  330
Weighted signal = −20 / 330 = −0.06  →  CONTESTED
```

3. Maps the score to a **position tier**:

| Weighted Signal | Verdict         | Max Allocation      |
|----------------|-----------------|---------------------|
| > 0.7          | Strong Bullish  | Up to 20% of portfolio |
| 0.5 – 0.7      | Moderate Bullish| Up to 15%           |
| 0.2 – 0.5      | Lean Bullish    | Up to 10%           |
| −0.2 to +0.2   | Contested       | HOLD — no position  |
| −0.5 to −0.2   | Lean Bearish    | Avoid / reduce      |
| < −0.5         | Strong Bearish  | SELL / exit         |

Portfolio Manager inputs needed: **portfolio value**, **current drawdown**, **existing sector exposure**.

---

### Step 3 — Apply Risk Manager Hard Caps

Run `/risk-manager` after the Portfolio Manager decision. Even a unanimous bullish signal can be overridden.

**Hard cap triggers:**

| Flag | Cap |
|------|-----|
| Annualised volatility > 40% | Max 5% of portfolio |
| Negative FCF for 3+ consecutive years | Max 5% of portfolio |
| Debt/Equity > 3× | Max 5% of portfolio |
| Active SEBI enforcement order (India) | 0% — exclude |
| Active SEC investigation (Global) | 0% — exclude |
| Promoter pledge > 50% (India) | Max 2% |

**Risk Status color:**
- 🟢 GREEN — no flags, full allocation approved
- 🟡 YELLOW — one or more caps active, allocation constrained
- 🔴 RED — zero allocation; position excluded

**Rule:** Analyst signals control the *direction*. Risk Manager controls the *size*.

---

### Step 4 — Final Decision

```
Final position = min(Portfolio Manager allocation, Risk Manager cap)
```

If Portfolio Manager says 15% and Risk Manager caps at 5% → position = 5%.

---

## Recommended Committee Compositions

**Value screen (India):**
`/warren-buffett` + `/ben-graham` + `/rakesh-jhunjhunwala` → `/portfolio-manager` → `/risk-manager`

**Growth screen:**
`/cathie-wood` + `/stanley-druckenmiller` + `/peter-lynch` → `/portfolio-manager` → `/risk-manager`

**Full committee (max conviction):**
Run all 13 investors → `/fundamentals-agent` + `/valuation-agent` + `/sentiment-agent` → `/portfolio-manager` → `/risk-manager`

**Quick 3-lens check:**
Pick 3 investors with different philosophies (e.g. value + growth + macro) for a fast sanity check before deeper research.

---

## Pre-Vote Data Layer (optional)

For a more data-grounded committee, run the analytical agents first and share their output with the investor skills:

1. `/fundamentals-agent` → financial health score
2. `/valuation-agent` → intrinsic value estimate + margin of safety
3. `/sentiment-agent` → news sentiment + insider signals

Then run investor skills with this data already in context — they'll produce sharper signals.
