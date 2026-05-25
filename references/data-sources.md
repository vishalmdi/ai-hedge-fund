# Data Sources — Canonical Protocol

> This is the authoritative reference for all AI Hedge Fund skills. Every skill embeds a copy of this protocol inline for standalone use. Update here first; then run the bulk-update script to propagate changes.

## ⚠️ Golden Rule

Use ONLY free, publicly available sources. Never use paid MCP tools (Bigdata.com, Bloomberg, Refinitiv, etc.). Use `WebSearch` or `WebFetch` for all data fetching.

---

## 🇮🇳 India — Price Protocol

### Current Market Price (4-Step Mandatory Protocol)

**Step 0 — Find correct URLs (one-time per stock, before fetching anything)**
- Groww: `WebSearch "[COMPANY NAME] site:groww.in/stocks"` → copy the exact URL slug (e.g. `latent-view-analytics-ltd`)
- Tickertape: `WebSearch "[NSE TICKER] site:tickertape.in/stocks"` → copy the exact URL slug (e.g. `latent-view-analytics-LATE`)
- stockanalysis.com: construct directly from NSE ticker → `stockanalysis.com/quote/nse/[TICKER]/`

**Step 1 — Fetch price from Tier 1 sources in this order**
1. `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/history/` → read FIRST row of OHLC table (date + close — most reliable "as of" date)
2. `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/` → price shown with exact timestamp "Apr DD, YYYY HH:MM IST"
3. `WebFetch https://groww.in/stocks/[groww-slug]` → price (date not shown explicitly on this page)
4. `WebFetch https://www.tickertape.in/stocks/[tickertape-slug]` → price shown "as of [date]"
5. Fallback: `WebFetch https://www.nseindia.com/get-quotes/equity?symbol=[TICKER]`
6. Last resort: `WebFetch https://www.bseindia.com/`

**Step 2 — Always extract and state the "as of" date**
Format: `"Closing price: ₹X as of [DD-Mon-YYYY]"` — NEVER report a price without its date.

**Step 3 — Reject prices older than the last market trading day**
- Indian markets closed Saturday, Sunday, and NSE holidays
- If today is Monday, last valid close = Friday's close
- If source date is >1 trading day old, skip it and try next source

**Step 4 — Cross-verify on stockanalysis.com**
- Read the FIRST row of the OHLC history table = most recent session's exact close
- Do NOT use the "current price" banner on any aggregator — it may be stale

> ⚠️ Never use Screener.in CMP — it caches stale prices.

---

## 🇮🇳 India — Complete Stock Data Fetch

Run this for EVERY stock analysed. Fetch all 7 pages; make the combined dataset available to all agents. Do not re-fetch individually per agent.

**STEP A — Find URLs (same as Step 0 above)**

**STEP B — Fetch these 7 pages**

1. **stockanalysis.com overview**: `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/`
   → Price + date+time, Market Cap, P/E, Forward P/E, EPS, Beta, RSI, 52W H/L, Avg Volume, Next earnings date, 1Y return

2. **stockanalysis.com history**: `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/history/`
   → First row = most recent OHLC + date (canonical price verification source)

3. **stockanalysis.com financials**: `WebFetch https://stockanalysis.com/quote/nse/[TICKER]/financials/`
   → Revenue, Net Income, EPS, FCF, Gross/Operating/EBITDA/Net margins (FY2021–TTM)

4. **Groww main page**: `WebFetch https://groww.in/stocks/[groww-slug]`
   → P/E, P/B, EPS, Book Value, Industry P/E, Market Cap, ROE, D/E, Sector, CEO, Promoter/FII/MF/Retail %, Revenue trend (5 years), Analyst ratings, Recent news

5. **Groww financials**: `WebFetch https://groww.in/stocks/[groww-slug]/company-financial`
   → Quarterly P&L (Revenue, EBITDA, Net Profit, EPS — last 5 quarters), Annual P&L (FY2021–FY2025), Balance Sheet (Assets, Liabilities, Equity, Book Value/share), Cash Flow (OCF, ICF, FCF annual), D/E trend

6. **Groww shareholding**: `WebFetch https://groww.in/stocks/[groww-slug]/share-holding`
   → 5-quarter trend: Promoter %, MF %, FII %, Retail % — flag any significant changes

7. **Tickertape**: `WebFetch https://www.tickertape.in/stocks/[tickertape-slug]`
   → Price + explicit date, P/E, P/B, EPS (TTM + FY), Quarterly Revenue/EBITDA/Net Income, Shareholding %, RSI (14-day), Volatility %, 1W/1M/3M/6M/1Y returns, Peer comparison (P/E, P/B)

**STEP C — Combined dataset routing (do not re-fetch per agent)**
- `fundamentals-agent`: Groww financials (P&L, BS, CF multi-year) + stockanalysis.com (margins)
- `valuation-agent`: stockanalysis.com (P/E, Forward P/E, FCF) + Groww (Book Value, Industry P/E) + Tickertape (peer multiples)
- `sentiment-agent`: Groww (analyst ratings, news) + Tickertape (RSI, returns, volatility)
- `risk-manager`: Tickertape (volatility %, RSI) + stockanalysis.com (Beta, Avg Volume) + Groww (D/E, shareholding)

---

## 🇮🇳 India — Supplementary Sources

**Financials — P&L, Balance Sheet, Cash Flows, Key Ratios**
- Primary: `WebFetch https://www.screener.in/company/[TICKER]/` (10+ years annual/quarterly, all ratios, peer comparison)
- Fallback: `WebFetch https://www.moneycontrol.com/financials/[company]/results/[ticker]`
- Cross-check: BSE official results `https://www.bseindia.com/corporates/Comp_Resultsnew.aspx`

**52-Week High / Low (for volatility estimation)**
- Extracted from stockanalysis.com or Groww (Complete Stock Data Fetch above)
- Estimate annualised σ: `σ ≈ ln(H/L) / √252` or quick proxy: `(H−L)/((H+L)/2)`

**Management Commentary & Concall Transcripts**
- Primary: Screener.in → company page → "Concalls" tab
- Fallback: `WebSearch "[company name] concall transcript Q[N] FY[YYYY] site:trendlyne.com OR site:bseindia.com"`
- Cross-check: BSE corporate announcements `https://www.bseindia.com/corporates/ann.html`

**Promoter Shareholding & Pledge Data**
- Use Groww shareholding page (fetched above) for quarterly trend
- For pledge data: `WebSearch "[TICKER] promoter pledge BSE site:bseindia.com"`

**Governance / Fraud / SEBI Orders**
- SEBI enforcement: `WebFetch https://www.sebi.gov.in/enforcement/orders.html`
- `WebSearch "[company name] SEBI order penalty fraud allegation site:sebi.gov.in OR site:bseindia.com"`
- `WebSearch "[company name] NCLT NCLAT fraud insider trading 2023 2024 2025"`

**Average Daily Volume (ADV)**
- Use Avg Volume from stockanalysis.com overview (fetched above)
- Fallback: `WebSearch "[TICKER] NSE average daily volume ADV"`

**News & Research (last 90 days only)**
- Approved: ET Markets, Mint, Business Standard, Hindu BusinessLine, CNBCTV18, Moneycontrol
- Excluded: Blogs, social media, unverified sources

---

## 🌍 Global — Free Source Hierarchy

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

## Data Integrity Rules

1. Cite source URL + date for every key figure used
2. Flag any data older than 6 months with ⚠️
3. If data unavailable after 2 attempts → disclose uncertainty; do not fabricate
4. Use actual ₹/$ values — no formulas or placeholders
5. For India stocks: always verify ticker on NSE (primary) before BSE
