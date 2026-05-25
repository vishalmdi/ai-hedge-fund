---
name: sentiment-agent
description: Analyze market sentiment and generate trading signals from news, social media, and analyst sentiment data. Performs NLP-based sentiment scoring, insider trading signals, and short interest analysis to gauge market psychology. Use to understand the prevailing market mood and contrarian opportunities.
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

Quantify and interpret the **aggregate sentiment** around a stock or sector to determine whether the market is overly optimistic (potential short), overly pessimistic (potential opportunity), or fairly calibrated.

## Sentiment Data Sources

### 1. News Sentiment Analysis
Analyze headlines and news flow from:
- Financial news (Bloomberg, Reuters, WSJ, CNBC)
- Company press releases
- SEC filings and regulatory newsflow
- Industry publications

**Scoring methodology**:
For each news item, classify as:
- **Very Positive**: Major beat, transformative deal, regulatory approval → +2
- **Positive**: Solid earnings, positive analyst initiation, product launch → +1
- **Neutral**: Routine update, mixed results → 0
- **Negative**: Miss, headwinds, management warning → −1
- **Very Negative**: Fraud allegations, catastrophic miss, regulatory action → −2

**Aggregate News Score** = Sum of all weighted news scores over trailing 30 days

| Aggregate Score | Interpretation |
|----------------|---------------|
| > +5 | Very bullish sentiment |
| +2 to +5 | Bullish sentiment |
| −2 to +2 | Neutral sentiment |
| −5 to −2 | Bearish sentiment |
| < −5 | Very bearish sentiment |

### 2. Insider Trading Signals
Analyze Form 4 filings (SEC mandatory disclosure):

**Buys** (Bullish signal):
| Type | Signal Strength |
|------|----------------|
| CEO/CFO open market purchase (>$500K) | Very strong bullish |
| CEO/CFO open market purchase (<$500K) | Moderate bullish |
| Director/officer cluster buying | Strong bullish |
| Stock grant (partial buyback of shares) | Weak bullish |

**Sells** (Context-dependent):
| Type | Signal |
|------|--------|
| 10b5-1 planned sale | Neutral (pre-scheduled) |
| Open market sale: routine diversification | Mild bearish |
| Open market sale: large/unusual amount | Bearish |
| Cluster selling by multiple insiders | Strong bearish |
| Pre-announcement selling | Red flag / investigation needed |

**Insider Score Calculation**:
Net insider signal = (Bullish events × weight) − (Bearish events × weight)

| Score Range | Interpretation |
|-------------|---------------|
| > +3 | Clear insider buying signal |
| +1 to +3 | Moderate insider bullishness |
| −1 to +1 | Mixed/neutral insider sentiment |
| −3 to −1 | Insider selling concerns |
| < −3 | Heavy insider distribution |

### 3. Short Interest Analysis
| Short Interest as % Float | Signal |
|--------------------------|--------|
| > 30% | High short interest → potential squeeze OR well-founded bearish view |
| 20–30% | Elevated short interest — scrutinize fundamentals |
| 10–20% | Moderate short interest |
| 5–10% | Low-moderate short interest |
| < 5% | Low short interest — little bearish conviction |

**Short Interest Trend**:
- Increasing rapidly → growing bearish conviction → more concerning
- Decreasing rapidly → short covering → potential liquidity-driven rally

**Days to Cover** (Short Interest / Average Daily Volume):
- > 10 days: Potential short squeeze if good news arrives
- 5–10 days: Moderate squeeze potential
- < 5 days: Easily managed, not a squeeze risk/catalyst

### 4. Options Market Sentiment
**Put/Call Ratio** for the stock:
| P/C Ratio | Interpretation |
|-----------|---------------|
| > 1.5 | Heavy put buying → bearish market expectation |
| 1.2–1.5 | Elevated put buying → cautious |
| 0.7–1.2 | Balanced / neutral positioning |
| 0.5–0.7 | Elevated call buying → bullish expectation |
| < 0.5 | Heavy call buying → possibly overleveraged bullishness |

**Implied Volatility (IV)**:
- IV significantly above historical vol → market pricing fear → potential buying opportunity if fundamentals good
- IV significantly below historical vol → complacency → potential risk spike ahead

### 5. Social Media & Retail Sentiment
(Where data available)

**Signals from retail sentiment aggregators**:
- High Reddit/Twitter mentions + positive tone → retail momentum building
- High mentions + negative tone → potential panic selling
- WallStreetBets attention → WARNING: short-term volatility may spike, not an investment signal
- Analyst social media engagement → can amplify moves

**Contrarian read**: Extreme retail bullishness (euphoric social media) → often a top signal
Extreme retail panic → often a bottom signal

## Composite Sentiment Score

Weight each signal type:

| Signal Source | Weight |
|--------------|--------|
| News sentiment | 30% |
| Insider activity | 35% |
| Short interest trend | 20% |
| Options market | 15% |

**Composite Score** (−10 to +10):
| Score | Signal |
|-------|--------|
| > +6 | Strongly Bullish |
| +3 to +6 | Bullish |
| −3 to +3 | Neutral |
| −6 to −3 | Bearish |
| < −6 | Strongly Bearish |

## Contrarian vs. Momentum Interpretation

**When sentiment is extreme → contrarian opportunity**:
- Extreme bearishness: (Score < −7) + low insider selling + short squeeze potential = contrarian buy
- Extreme bullishness: (Score > +7) + insiders selling + high call/put = contrarian short

**When sentiment aligns with fundamental trend → momentum opportunity**:
- Improving fundamentals + rising sentiment = acceleration signal
- Deteriorating fundamentals + falling sentiment = compounding negative

## Output Format

Produce a structured sentiment report:

1. **News Sentiment Summary**
   - Key positive/negative news items (last 30 days)
   - Aggregate news score with interpretation

2. **Insider Activity Analysis**
   - List of significant transactions
   - Net insider signal with interpretation

3. **Short Interest Profile**
   - Current short interest %, trend, days to cover
   - Squeeze catalysts or fundamental validation

4. **Options Market Reading**
   - Put/call ratio, IV vs. historical
   - Market positioning interpretation

5. **Composite Sentiment Score**
   - Weighted score calculation
   - Contrarian vs. momentum interpretation

6. **Signal**
   - Bullish / Bearish / Neutral
   - Confidence (0–100)
   - Key sentiment driver summary

Note: Sentiment signals alone are insufficient — always combine with fundamental analysis. Flag when sentiment is an **amplifier** vs. when it's a **driver** of the investment case.

## Disclaimer

This skill is for **educational and informational purposes only**. It does not constitute financial advice, investment advice, or a recommendation to buy or sell any security. All analysis produced is illustrative. Do not make investment decisions based solely on this output. Past performance of any framework is not indicative of future results.
