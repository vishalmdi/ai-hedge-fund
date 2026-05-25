# AI Hedge Fund — Free Claude Skills

**An AI investment committee for Claude.** 13 legendary investor frameworks + 5 system agents, all running on Claude. Free plan compatible. No API keys.

## Install Everything — One Command

```bash
npx skills add vishalmdi/ai-hedge-fund --all -g
```

Then in Claude Code:

```
/warren-buffett     Analyze [stock name]
/portfolio-manager  Synthesize the committee signals
/risk-manager       Apply hard position limits
```

---

## How It Works

The committee runs in 4 steps:

**1. Pick your investors** — run 2–13 investor skills on the same stock. Each produces a signal and a confidence score (0–100).

**2. Synthesize** — `/portfolio-manager` computes a confidence-weighted consensus:
```
Weighted signal = Σ(signal × confidence) / Σ(confidence)
Bullish = +1 · Neutral = 0 · Bearish = −1
```
The score maps to a position tier: Strong Bullish (up to 20%) → Contested (Hold) → Strong Bearish (Sell).

**3. Risk check** — `/risk-manager` applies hard caps regardless of analyst votes: volatility limits, FCF flags, governance red flags, VaR limits.

**4. Final decision** — `min(Portfolio Manager allocation, Risk Manager cap)`. The analysts control direction. The Risk Manager controls size.

Full workflow documented in [`references/committee-workflow.md`](references/committee-workflow.md).

---

## The Roster

### Investor Skills (13)

| Skill | Investor | Framework |
|-------|----------|-----------|
| `/warren-buffett` | Warren Buffett | Moat analysis, owner earnings DCF, margin of safety |
| `/ben-graham` | Benjamin Graham | Net-net, NCAV, balance sheet conservatism |
| `/charlie-munger` | Charlie Munger | Mental models, ROIC, latticework of disciplines |
| `/peter-lynch` | Peter Lynch | GARP, PEG ratio, ten-bagger pattern recognition |
| `/phil-fisher` | Philip Fisher | Scuttlebutt, 15-point qualitative quality screen |
| `/bill-ackman` | Bill Ackman | Activist value, concentrated positions, sum-of-parts |
| `/mohnish-pabrai` | Mohnish Pabrai | Dhandho, asymmetric payoff, cloning |
| `/aswath-damodaran` | Aswath Damodaran | Narrative + numbers DCF, valuation discipline |
| `/cathie-wood` | Cathie Wood | Disruptive innovation, platform economics, 5-year horizon |
| `/stanley-druckenmiller` | Stanley Druckenmiller | Macro liquidity, momentum, asymmetric bets |
| `/michael-burry` | Michael Burry | Deep value, balance sheet forensics, contrarian thesis |
| `/nassim-taleb` | Nassim Taleb | Fragility, tail risk, antifragility, black swan positioning |
| `/rakesh-jhunjhunwala` | Rakesh Jhunjhunwala | India macro, multi-bagger growth, long-term conviction |

### System Agents (5)

| Skill | Role |
|-------|------|
| `/portfolio-manager` | Aggregates investor signals → weighted consensus → position sizing |
| `/risk-manager` | Hard position limits, VaR, drawdown control, veto authority |
| `/sentiment-agent` | News sentiment, insider signals, short interest, NLP scoring |
| `/fundamentals-agent` | Financial health score: profitability, growth, stability, efficiency |
| `/valuation-agent` | Intrinsic value via DCF (owner earnings), Graham Number, EV/EBITDA |

---

## Quick Start

### Claude Code

```bash
# 1. Install all 18 skills globally
npx skills add vishalmdi/ai-hedge-fund --all -g

# 2. Open Claude Code in any directory
# 3. Run an investor skill — Claude will ask for the stock
/warren-buffett
/cathie-wood

# 4. Run the committee synthesis
/portfolio-manager

# 5. Apply risk limits
/risk-manager
```

### Claude Web

1. Download the `.skill` files from [Releases](https://github.com/vishalmdi/ai-hedge-fund/releases)
2. Open [claude.ai](https://claude.ai) → hamburger menu → **Customize Claude**
3. Upload the `.skill` files you want
4. Start a new chat and type the stock name — Claude activates the framework automatically

---

## Sample Prompts

Skills work on any publicly traded stock — India (NSE/BSE), US, global.

### 🇺🇸 US / Global Stocks

**Value vs. Growth debate on NVIDIA:**
```
/warren-buffett
/cathie-wood
/michael-burry
Analyze NASDAQ: NVDA. Signal (Bullish / Bearish / Neutral) and confidence 0–100.
```

**Full Apple committee:**
```
/warren-buffett
/charlie-munger
/peter-lynch
/nassim-taleb
Analyze NASDAQ: AAPL. Signal + confidence 0–100 + 2-sentence reasoning each.
```

**Tesla — high conviction disagreement:**
```
/cathie-wood
/ben-graham
/nassim-taleb
Analyze NASDAQ: TSLA. Signal + confidence + key risk.
```

**Synthesize + size position (US portfolio):**
```
/portfolio-manager
Portfolio $100,000. No existing position. Drawdown 0%. Synthesize above signals.
```

**Apply risk limits:**
```
/risk-manager
Assess NVDA. Annualised volatility, FCF history, governance flags. Output risk color.
```

---

### 🇮🇳 India Stocks

**India tech + value committee on Zomato:**
```
/warren-buffett
/cathie-wood
/rakesh-jhunjhunwala
Analyze NSE: ZOMATO. Signal + confidence 0–100.
```

**Deep value screen on HDFC Bank:**
```
/ben-graham
/aswath-damodaran
/mohnish-pabrai
Analyze NSE: HDFCBANK. Signal + confidence + valuation summary.
```

**Full committee synthesis (India):**
```
/portfolio-manager
Portfolio ₹10 lakhs. No existing position. Drawdown 0%. Synthesize above signals.
```

---

### Claude Web version (any stock)
```
Analyze NASDAQ: NVDA as Warren Buffett, Cathie Wood, and Michael Burry.
Each: Signal (Bullish / Bearish / Neutral) + Confidence (0–100) + 2-sentence reasoning.
Then run /portfolio-manager: Portfolio $50,000. No position. Drawdown 0%.
```

---

## Example Analyses

Live committee runs on real stocks — showing the full workflow from investor votes → weighted consensus → Risk Manager verdict.

| Stock | Committee | Verdict | File |
|-------|-----------|---------|------|
| NVIDIA (NVDA) | Buffett + Cathie Wood + Burry | 🔴 Lean Bearish (−0.244) · YELLOW risk · 5% cap | [examples/nvidia-nvda-committee.html](examples/nvidia-nvda-committee.html) |

**Key metrics from the NVDA run (May 22, 2026):**
- Price $215.33 · Market cap $5.22T · FCF $119B · Net margin 62.97%
- Buffett: Bearish 68 — intrinsic value $74.63, MoS −65%
- Cathie Wood: Bullish 85 — AI platform in inning 3, $1T+ TAM
- Burry: Bearish 72 — Cisco 2000 parallel, 64% customer concentration
- Weighted signal: **−0.244** → Lean Bearish → **AVOID / TRIM**
- Risk Manager: annualised σ ≈ 58.7%, max position capped at **5%** of portfolio

> Open [examples/](examples/) to browse all analysis files.

---

## Data Sources — Free Only

All skills use only free, publicly available data. No API keys, no subscriptions.

**India stocks:** stockanalysis.com · Groww · Tickertape · Screener.in · BSE/NSE
**Global stocks:** Yahoo Finance · finviz · stockanalysis.com · macrotrends · SEC EDGAR

Full protocol: [`references/data-sources.md`](references/data-sources.md)

---

## Install Options

**All 18 skills (recommended):**
```bash
npx skills add vishalmdi/ai-hedge-fund --all -g
```

**Specific skills only:**
```bash
npx skills add vishalmdi/ai-hedge-fund -s warren-buffett -s portfolio-manager -s risk-manager -g
```

**Verify installation:**
```bash
npx skills list
```

---

## Contributing

Proposing a new investor skill? See [CONTRIBUTING.md](CONTRIBUTING.md) or [open an issue](https://github.com/vishalmdi/ai-hedge-fund/issues/new/choose).

Skill validation: `python3 validate.py`

---

## Disclaimer

**For educational and informational purposes only.** This repository and its skills do not constitute financial advice, investment advice, or a recommendation to buy or sell any security. All analysis produced is illustrative. Do not make investment decisions based solely on AI-generated output. Past performance of any framework is not indicative of future results.

---

*Built by [Vishal Jaiswal](https://jaiswal-vishal.vercel.app) · [LinkedIn](https://www.linkedin.com/in/vishal-jaiswal-analytics-leader/)*
