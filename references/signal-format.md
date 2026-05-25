# Signal Format — Standard Output Contract

Every investor skill must end its analysis with a signal block in this exact format. The Portfolio Manager reads these to compute the weighted consensus.

---

## Required Signal Block

```
---
Signal:     Bullish | Bearish | Neutral
Confidence: 0–100
Reasoning:  [2–3 sentences covering the decisive factors]
---
```

**Rules:**
- Signal must be exactly one of: `Bullish`, `Bearish`, `Neutral` — no other values
- Confidence is an integer 0–100 representing how strongly the skill stands behind its signal
- Reasoning must be self-contained (the Portfolio Manager uses it to summarise the committee view)

---

## Confidence Scale

| Range  | Meaning |
|--------|---------|
| 90–100 | Exceptional conviction — all key criteria clearly met or clearly failed |
| 70–89  | High conviction — strong evidence, minor uncertainties |
| 50–69  | Moderate conviction — mixed signals, reasonable thesis |
| 30–49  | Low conviction — outside the skill's circle of competence, or data is thin |
| 0–29   | Minimal conviction — significant concerns about data quality or comprehension |

---

## Examples

**Bullish example (Warren Buffett on a wide-moat compounder):**
```
---
Signal:     Bullish
Confidence: 82
Reasoning:  20-year ROE consistently above 25%, operating margins expanding, debt-free
            balance sheet, and a DCF using owner earnings yields 35% margin of safety
            at current price. Management has repurchased 18% of shares over 5 years.
---
```

**Bearish example (Ben Graham on a loss-making growth stock):**
```
---
Signal:     Bearish
Confidence: 90
Reasoning:  NCAV per share is ₹8 against a market price of ₹220 — no margin of safety
            on any balance-sheet measure. Accumulated losses wipe out book value.
            No net-net criteria are met; Graham's framework cannot support investment.
---
```

**Neutral example (Mohnish Pabrai awaiting a better entry):**
```
---
Signal:     Neutral
Confidence: 45
Reasoning:  Dhandho setup is forming — dominant market position with limited downside
            if growth slows — but current price does not offer the "tails I don't lose
            much" asymmetry Pabrai requires. Monitoring for a 20–30% price correction.
---
```

---

## What Happens to Your Signal

The Portfolio Manager feeds your signal and confidence into the weighted consensus formula:

```
Bullish = +1  ·  Neutral = 0  ·  Bearish = −1

Weighted score = Σ(numeric_signal × confidence) / Σ(confidence)
```

A 90-confidence Bearish vote carries 3× the weight of a 30-confidence Bearish vote. High confidence, clear reasoning, and strong evidence move the needle.
