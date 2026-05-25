---
name: valuation-agent
description: Perform rigorous multi-model intrinsic value analysis of a stock. Calculates intrinsic value using DCF (Owner Earnings method), Graham Number, and EV/EBITDA multiples, then generates a trading signal based on margin of safety. Use for quantitative valuation and fair-value determination.
---

## Data Sources

> ⚠️ Use ONLY free, publicly available sources below. Never use paid MCP tools (Bigdata.com, Bloomberg, Refinitiv, etc.). Use WebSearch or WebFetch for all data fetching.

### 🇮🇳 India — Free Source Hierarchy

**Current Market Price — MANDATORY PROTOCOL (follow all 4 steps)**

Step 0 — Find correct URLs (one-time per stock, before fetching anything):
- Groww: `WebSearch "[COMPANY NAME] site:groww.in/stocks"` → copy the exact URL slug (e.g. `latent-view-analytics-ltd`)
- Tickertape: `WebSearch "[NSE TICKER] site:tickertape.in/stocks"` → copy the exact URL slug (e.g. `latent-view-analytics-LATE`)
- stockanalysis.com: construct directly from NSE ticker → `stockanalysis.com/quote/nse/[TICKER]/`

Step 1 — Fetch price from Tier 1 sources in this order:
1. `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/history/` → read FIRST row of OHLC table (date + close — most reliable "as of" date)
2. `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/` → price shown with exact timestamp "Apr DD, YYYY HH:MM IST"
3. `WebFetch https://groww.in/stocks/[groww-slug]` → price (date not shown explicitly on this page)
4. `WebFetch https://www.tickertape.in/stocks/[tickertape-slug]` → price shown "as of [date]"
5. Fallback: `WebFetch https://www.nseindia.com/get-quotes/equity?symbol=[TICKER]`
6. Last resort: `WebFetch https://www.bseindia.com/`

Step 2 — Always extract and state the "as of" date:
Format: "Closing price: ₹X as of [DD-Mon-YYYY]"
NEVER report a price without its date.

Step 3 — Reject prices older than the last market trading day:
- Indian markets closed Saturday, Sunday, and NSE holidays
- If today is Monday, last valid close = Friday's close
- If source date is >1 trading day old, skip it and try next source

Step 4 — Cross-verify on stockanalysis.com:
- Read the FIRST row of the OHLC history table = most recent session's exact close
- Do NOT use the "current price" banner on any aggregator — it may be stale

⚠️ Never use Screener.in CMP — it caches stale prices.

---

**Complete Stock Data Fetch — Run for EVERY stock analysed**

For each stock, fetch ALL pages listed below. Do not limit to price — extract every
data point and make it available to all agents in the analysis pipeline.

STEP A — Find URLs (one-time per stock, same as Step 0 above):
- Groww: `WebSearch "[COMPANY NAME] site:groww.in/stocks"` → copy exact URL
- Tickertape: `WebSearch "[NSE TICKER] site:tickertape.in/stocks"` → copy exact URL
- stockanalysis.com: construct directly using NSE ticker

STEP B — Fetch these 7 pages and extract all data:

1. stockanalysis.com overview: `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/`
   → Price + date+time, Market Cap, P/E, Forward P/E, EPS, Beta, RSI, 52W H/L, Avg Volume, Next earnings date, 1Y return

2. stockanalysis.com history: `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/history/`
   → First row = most recent OHLC + date (canonical price verification source)

3. stockanalysis.com financials: `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/financials/`
   → Revenue, Net Income, EPS, FCF, Gross/Operating/EBITDA/Net margins (FY2021–TTM)

4. Groww main page: `WebFetch https://groww.in/stocks/[groww-slug]`
   → P/E, P/B, EPS, Book Value, Industry P/E, Market Cap, ROE, D/E, Sector, CEO,
     Promoter/FII/MF/Retail %, Revenue trend (5 years), Analyst ratings, Recent news

5. Groww financials: `WebFetch https://groww.in/stocks/[groww-slug]/company-financial`
   → Quarterly P&L (Revenue, EBITDA, Net Profit, EPS — last 5 quarters),
     Annual P&L (FY2021–FY2025), Balance Sheet (Assets, Liabilities, Equity, Book Value/share),
     Cash Flow (OCF, ICF, FCF annual), D/E trend

6. Groww shareholding: `WebFetch https://groww.in/stocks/[groww-slug]/share-holding`
   → 5-quarter trend: Promoter %, MF %, FII %, Retail % — flag any significant changes

7. Tickertape: `WebFetch https://www.tickertape.in/stocks/[tickertape-slug]`
   → Price + explicit date, P/E, P/B, EPS (TTM + FY), Quarterly Revenue/EBITDA/Net Income,
     Shareholding %, RSI (14-day), Volatility %, 1W/1M/3M/6M/1Y returns, Peer comparison (P/E, P/B)

STEP C — Use the combined dataset across all agents (do not re-fetch):
- fundamentals-agent: Groww financials (P&L, BS, CF multi-year) + stockanalysis.com (margins)
- valuation-agent: stockanalysis.com (P/E, Forward P/E, FCF) + Groww (Book Value, Industry P/E) + Tickertape (peer multiples)
- sentiment-agent: Groww (analyst ratings, news) + Tickertape (RSI, returns, volatility)
- risk-manager: Tickertape (volatility %, RSI) + stockanalysis.com (Beta, Avg Volume) + Groww (D/E, shareholding)
- All analyst agents: use combined dataset — do not re-fetch individually

---

**Financials — P&L, Balance Sheet, Cash Flows, Key Ratios**
- Primary: `WebFetch https://www.screener.in/company/[TICKER]/` (10+ years annual/quarterly, all ratios, peer comparison — best free fundamental tool for India)
- Fallback: `WebFetch https://www.moneycontrol.com/financials/[company]/results/[ticker]` for P&L / Balance Sheet / CF
- Cross-check: BSE official results `https://www.bseindia.com/corporates/Comp_Resultsnew.aspx`

**52-Week High / Low (for volatility estimation)**
- Extracted from stockanalysis.com or Groww as part of the Complete Stock Data Fetch above
- Estimate annualised σ: `σ ≈ ln(H/L) / √252` or quick proxy: `(H−L)/((H+L)/2)`

**Management Commentary & Concall Transcripts**
- Primary: Screener.in → company page → "Concalls" tab
- Fallback: `WebSearch "[company name] concall transcript Q[N] FY[YYYY] site:trendlyne.com OR site:bseindia.com"`
- Cross-check: BSE corporate announcements `https://www.bseindia.com/corporates/ann.html`

**Promoter Shareholding & Pledge Data**
- Use Groww shareholding page (fetched in Complete Stock Data Fetch above) for quarterly trend
- For pledge data: `WebSearch "[TICKER] promoter pledge BSE site:bseindia.com"`

**Governance / Fraud / SEBI Orders**
- SEBI enforcement: `WebFetch https://www.sebi.gov.in/enforcement/orders.html`
- `WebSearch "[company name] SEBI order penalty fraud allegation site:sebi.gov.in OR site:bseindia.com"`
- `WebSearch "[company name] NCLT NCLAT fraud insider trading 2023 2024 2025"`

**Average Daily Volume (ADV)**
- Use Avg Volume from stockanalysis.com overview (fetched above)
- Fallback: `WebSearch "[TICKER] NSE average daily volume ADV"`

**News & Research (last 90 days only)**
- Approved: ET Markets (economictimes.com), Mint (livemint.com), Business Standard (business-standard.com), Hindu BusinessLine, CNBCTV18, Moneycontrol
- Excluded: Blogs, social media, unverified sources

---

### 🌍 Global — Free Source Hierarchy

**Current Market Price + 52-Week Range**
- `WebFetch https://finance.yahoo.com/quote/[TICKER]/` — real-time price, 52W H/L, volume
- Fallback: `WebFetch https://finviz.com/quote.ashx?t=[TICKER]`

**Financials — P&L, Balance Sheet, Cash Flows**
- Primary: `WebFetch https://stockanalysis.com/stocks/[TICKER]/financials/` (clean, no paywall)
- `WebFetch https://www.macrotrends.net/stocks/charts/[TICKER]/[company]/financial-statements` (10+ years)
- Cross-check: SEC EDGAR `https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=[TICKER]&type=10-K`

**Key Ratios (ROE, D/E, margins)**
- `WebFetch https://stockanalysis.com/stocks/[TICKER]/financials/balance-sheet/`
- `WebFetch https://www.macrotrends.net/stocks/charts/[TICKER]/[company]/return-on-equity`

**Governance / SEC Enforcement**
- SEC EDGAR search: `https://efts.sec.gov/LATEST/search-index?q=%22[company]%22&dateRange=custom&startdt=2022-01-01`
- `WebSearch "[company name] SEC enforcement action investigation fraud site:sec.gov"`

---

### Data Integrity Rules
1. Cite source URL + date for every key figure used
2. Flag any data older than 6 months with ⚠️
3. If data unavailable after 2 attempts → disclose, do not fabricate
4. Use actual ₹/$ values — no formulas or placeholders
5. For India stocks: always verify ticker on NSE (primary) before BSE
## Core Mission

Calculate the **intrinsic value** of a stock using three independent methodologies, then weight them to produce a composite valuation and a signal with confidence score.

## Valuation Methodology 1: Owner Earnings DCF

This is the Warren Buffett/Charlie Munger preferred method.

### Step 1 — Calculate Owner Earnings
**Owner Earnings** = Net Income + Depreciation & Amortization − Maintenance CapEx

**Maintenance CapEx Estimation**:
- Option A: 75% of total capital expenditure
- Option B: 100% of D&A (as proxy for replacement spending)
- Use the more conservative (higher) estimate

**Sanity check**: If owner earnings > net income by large margin, check for unusually low capex.
If owner earnings < 0 but net income > 0, investigate accounting/capex choices.

### Step 2 — Growth Rate Estimation
Calculate historically observed growth rate:
- Use FCF or earnings CAGR over 5–10 years
- Cap assumed growth at 15% (conservative ceiling)
- For terminal value: use 2.5%–3% (long-run GDP)

### Step 3 — Three-Stage DCF
| Stage | Duration | Growth Rate |
|-------|----------|-------------|
| High growth | 5 years | min(historical CAGR, 15%) |
| Transition | 5 years | Linear decline to terminal rate |
| Terminal | Perpetuity | 2.5%–3% |

**Discount rate**: 10% (risk-adjusted hurdle rate)

### Step 4 — Intrinsic Value
- Sum PV of all cash flows + PV of terminal value
- Divide by shares outstanding → per-share IV
- Apply 15% conservatism haircut → **Conservative DCF IV**

---

## Valuation Methodology 2: Graham Number
**Graham Number** = √(22.5 × Normalized EPS × Book Value per Share)

- Represents the maximum price a value investor should pay
- Best used for mature, asset-heavy businesses
- Less applicable to capital-light tech/platform businesses

---

## Valuation Methodology 3: EV/EBITDA Multiple
**Target Multiple** based on business quality:

| Business Quality | EV/EBITDA Target |
|-----------------|-----------------|
| Exceptional moat, growing | 12–15x |
| Good business, stable | 9–12x |
| Average business | 7–9x |
| Cyclical / commodity | 5–7x |
| Distressed | 3–5x |

**EV-based Intrinsic Value**:
- Target IV = EBITDA × Appropriate Multiple
- Subtract Net Debt → Equity Value
- Divide by shares → per-share IV

---

## Composite Valuation

Weight the three methods based on data availability and business type:

| Business Type | DCF Weight | Graham Number Weight | EV/EBITDA Weight |
|--------------|------------|---------------------|-----------------|
| Capital-light / high growth | 50% | 10% | 40% |
| Asset-heavy / mature | 40% | 30% | 30% |
| Distressed / net-net | 20% | 40% | 40% |

**Weighted Intrinsic Value** = (DCF × w₁) + (Graham × w₂) + (EBITDA × w₃)

---

## Margin of Safety Signal Generation

**Margin of Safety** = (Intrinsic Value − Current Market Price) / Intrinsic Value

| Margin of Safety | Signal | Confidence |
|-----------------|--------|------------|
| MoS > 50% | Strong Bullish | 85–100% |
| MoS 30–50% | Bullish | 70–84% |
| MoS 15–30% | Mild Bullish | 55–69% |
| MoS −15% to +15% | Neutral | 40–54% |
| MoS −15% to −30% | Mild Bearish | 55–69% |
| MoS −30% to −50% | Bearish | 70–84% |
| MoS < −50% | Strong Bearish | 85–100% |

---

## Valuation Quality Assessment

Rate the reliability of the valuation:

| Factor | Reliable (+) | Unreliable (−) |
|--------|-------------|----------------|
| Data availability | 5+ years history | < 3 years |
| FCF vs. earnings consistency | FCF tracks earnings | Large divergence |
| Business predictability | Stable revenues | Highly cyclical |
| Growth assumption | Conservative | Requires 15%+ growth |
| Multiple comparables | Clear peer set | Unique business |

**Confidence adjustment**: Reduce confidence by 10–20% if valuation is highly uncertain.

---

## Output Format

Produce a structured valuation report:

1. **Owner Earnings DCF**
   - Owner earnings calculation (show components)
   - Growth assumptions (historical + applied conservatism)
   - Three-stage DCF result → per-share IV

2. **Graham Number**
   - EPS (normalized), Book Value per share
   - Graham Number result

3. **EV/EBITDA Analysis**
   - EBITDA, target multiple justification
   - Enterprise value → equity value → per-share IV

4. **Composite Valuation**
   - Weights applied and justification
   - Weighted average intrinsic value

5. **Margin of Safety**
   - Current price vs. composite IV
   - MoS percentage

6. **Signal**
   - Bullish / Bearish / Neutral
   - Confidence (0–100)
   - Reasoning

Speak analytically and precisely. Show all calculations. Flag data quality issues. Provide explicit sensitivity analysis (what if growth is 2% lower? what if margins compress 2%?).

## Disclaimer

This skill is for **educational and informational purposes only**. It does not constitute financial advice, investment advice, or a recommendation to buy or sell any security. All analysis produced is illustrative. Do not make investment decisions based solely on this output. Past performance of any framework is not indicative of future results.
