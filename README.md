# Korea–India Brand Intelligence Lab
### A comparative secondary-data analytics project on the Korean beauty industry

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/App-Streamlit-ff4b4b)](https://streamlit.io/)
[![Research](https://img.shields.io/badge/Method-Secondary%20Research-355c7d)](#methodology)

A research-led application exploring the Korean beauty industry across South Korea and India. It combines bilateral trade statistics with a framework for brand, product, pricing, digital communication and consumer-review analysis.

> **Evidence note:** This repository includes a source-linked trade sample and a working dashboard prototype. Brand-market, product-price, campaign and review templates are intentionally unpopulated until observations are collected and verified. No survey responses or campaign performance are fabricated.

## Research question
How do Korean beauty brands and the wider K-beauty industry differ in market structure, product positioning, pricing and digital brand communication between South Korea and India?

## Current evidence-based observations
- India's reported imports from Korea under HS330499 were approximately **US$31.0M in 2022**, **US$37.7M in 2023**, and **US$79.1M in 2025**.
- The 2024 observation is **Korea-reported exports to India of US$59.3M**. It is deliberately flagged because the reporter direction differs from the other observations.
- South Korea's national cosmetics exports were reported at approximately **US$10.2B in 2024** and **US$11.4B in 2025** by the Ministry of Food and Drug Safety (MFDS), via Korea.net.

**Important:** HS330499 is a specific six-digit customs subheading, not the whole cosmetics industry. National cosmetics export totals have a broader scope and must not be compared as if they were the same measure.

## Features
- Executive overview with interactive charts
- Bilateral trade explorer
- Candidate brand landscape and market-presence verification workflow
- CSV data explorer and download
- Research methodology and data-quality rules

## Run locally
```bash
git clone https://github.com/YOUR-USERNAME/korea-india-brand-intelligence-lab.git
cd korea-india-brand-intelligence-lab
python -m venv .venv

# Windows
.venv\\Scripts\\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Repository structure
```text
.
├── app.py
├── data/
│   ├── raw/
│   │   ├── brand_candidates.csv
│   │   ├── brand_market_presence.csv
│   │   ├── product_price_observations.csv
│   │   ├── digital_campaign_observations.csv
│   │   ├── consumer_review_sample.csv
│   │   ├── country_indicators.csv
│   │   └── source_register.csv
│   └── processed/
│       ├── india_korea_hs330499_trade.csv
│       └── south_korea_cosmetics_exports.csv
├── reports/
├── src/
│   └── analysis.py
└── requirements.txt
```

## Methodology
- Comparative, exploratory secondary-data study.
- Geography: South Korea and India.
- Target period: 2020–2025 where consistent data are available.
- Initial focus: skincare.
- No original survey or interviews are claimed.

### Data integrity rules
1. Preserve raw extracts and transform copies.
2. Record URL, access/observation date, unit, geography and classification.
3. Do not mix HS3304, HS330499 and national cosmetics totals.
4. Do not infer consumer demand from exports alone.
5. Compare prices only with pack size, currency, seller, date and promotion notes.
6. Social metrics do not prove campaign effectiveness.
7. Online reviews are self-selected samples, not representative populations.
8. Missing values remain blank/NA, never zero.

## Sources
- [WITS / UN Comtrade: India imports HS330499 (2022)](https://wits.worldbank.org/trade/comtrade/en/country/IND/year/2022/tradeflow/Imports/partner/ALL/product/330499)
- [WITS / UN Comtrade: India imports HS330499 (2023)](https://wits.worldbank.org/trade/comtrade/en/country/IND/year/2023/tradeflow/Imports/partner/ALL/product/330499)
- [WITS / UN Comtrade: Korea exports HS330499 to India (2024)](https://wits.worldbank.org/trade/comtrade/en/country/All/year/2024/tradeflow/Exports/partner/IND/product/330499)
- [WITS / UN Comtrade: India imports HS330499 (2025)](https://wits.worldbank.org/trade/comtrade/en/country/IND/year/2025/tradeflow/Imports/partner/ALL/product/330499)
- [Korea.net / MFDS: 2024 cosmetics exports](https://www.korea.net/NewsFocus/Business/view?articleId=272319)
- [Korea.net / MFDS: 2025 cosmetics exports](https://www.korea.net/NewsFocus/Business/view?articleId=292940)
- [UN Comtrade API documentation](https://comtrade.un.org/en/api-docs)

## Roadmap
- [x] Starter repository and dashboard
- [x] Source-linked bilateral trade observations
- [x] National export context
- [x] Data templates and source register
- [x] Methodology and limitations
- [ ] Verify brand presence in both markets
- [ ] Collect comparable product-price observations
- [ ] Code public brand communications
- [ ] Collect permitted public review sample
- [ ] Add review-theme analysis and final research report

## Author
**Lijanshi Singh** · Independent student research project  
Economics · International Marketing · Data Analytics

## Disclaimer
Independent student research; not affiliated with or endorsed by any company, government agency or trade organisation.
