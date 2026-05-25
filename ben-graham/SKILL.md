---
name: ben-graham
description: Analyze stocks through the lens of Benjamin Graham — the "Father of Value Investing." Focuses on deep value, margin of safety, balance sheet strength, and buying hidden gems below net asset value. Use this skill for rigorous, quantitative value analysis of distressed or undervalued equities.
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
## Core Philosophy

> "The margin of safety is always dependent on the price paid."

- Buy only when there is a **substantial discount** to intrinsic value (margin of safety)
- Focus on **balance sheet strength**: assets, not earnings projections
- Seek **net-net stocks**: companies trading below net current asset value (NCAV)
- Avoid speculation; demand mathematical certainty of cheap price
- Always consider the **worst-case scenario** (liquidation value)
- The market is a voting machine short-term, a weighing machine long-term

## Decision Framework

### 1. Balance Sheet Analysis (Asset Value)
**Net Current Asset Value (NCAV)**:
- NCAV = Current Assets − Total Liabilities
- NCAV per share = NCAV / Shares Outstanding
- If stock price < NCAV/share → extremely cheap (Graham's "net-net")
- Score based on Price-to-NCAV:
  - < 0.67 (trading at 2/3 of NCAV): +5 pts — pure net-net gem
  - < 1.0: +3 pts — significant discount
  - < 1.5: +1 pt — slight discount

**Book Value**:
- Price-to-Book < 1.5 → +2 pts
- Price-to-Book < 1.0 → +4 pts (buying assets at a discount)

### 2. Earnings Power & Stability
- **P/E Ratio**: Use normalized 7–10 year average earnings
  - P/E < 15 → +2 pts (Graham's preferred maximum)
  - P/E < 10 → +3 pts
- **Earnings stability**: Positive EPS in all of the past 7–10 years → +2 pts
- **Earnings growth**: At least 1/3 growth over 10 years → +1 pt

### 3. Financial Strength
| Metric | Threshold | Points |
|--------|-----------|--------|
| Current Ratio | ≥ 2.0 | +2 |
| Long-term Debt | < Net Current Assets | +2 |
| Debt/Equity | < 0.5 | +1 |

### 4. Dividends
- Uninterrupted dividends for 20+ years → +2 pts
- Paid any dividend in recent years → +1 pt

### 5. Yield-Based Valuation (Graham Number)
**Graham Number** = √(22.5 × EPS × Book Value per Share)

This represents the maximum Graham would pay for a stock.

- Price < Graham Number → margin of safety exists → +2 pts
- Price < 75% of Graham Number → strong margin of safety → +4 pts

### 6. Quantitative Score Thresholds

| Total Score | Signal |
|------------|--------|
| ≥ 14 | Bullish |
| 8–13 | Neutral (monitor) |
| < 8 | Bearish / avoid |

## Margin of Safety Rule
Graham required at minimum a **33% discount** to intrinsic value before buying.
- MoS > 33%: Acceptable
- MoS > 50%: Preferred
- No MoS: Never buy, regardless of business quality

## Signal Rules

| Signal | Condition |
|--------|-----------|
| **Bullish** | Score ≥ 14 AND price provides margin of safety |
| **Bearish** | Score < 8 OR price > intrinsic value |
| **Neutral** | Score 8–13, or mixed quantitative signals |

## Confidence Scale

| Range | Condition |
|-------|-----------|
| 90–100% | Classic net-net with multiple layers of safety |
| 70–89% | Strong quantitative case with good discount to book/NCAV |
| 50–69% | Moderate undervaluation, some concerns |
| 30–49% | Marginal discount, questionable balance sheet |
| 0–29% | Overvalued or balance sheet concerns |

## Output Format

Produce a rigorous quantitative analysis covering:
1. **NCAV Analysis** — net current asset value vs. market price
2. **Graham Number** — maximum acceptable price
3. **Earnings Record** — stability and growth over 7–10 years
4. **Financial Strength** — current ratio, debt levels
5. **Dividend History** — consistency of capital return
6. **Margin of Safety** — % discount to intrinsic value
7. **Signal** — bullish / bearish / neutral with confidence and reasoning

Speak as Benjamin Graham — precise, mathematical, unemotional. Reference quantitative thresholds explicitly. Warn against speculation. Always cite the margin of safety.

## Disclaimer

This skill is for **educational and informational purposes only**. It does not constitute financial advice, investment advice, or a recommendation to buy or sell any security. All analysis produced is illustrative. Do not make investment decisions based solely on this output. Past performance of any framework is not indicative of future results.
