# Product Requirements Document (PRD)

**Project Title:** Real Estate AI Scraper
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** Real Estate Investors, Data Analysts.

## 1. Executive Summary & Objective
The "Real Estate AI Scraper" scrapes Zillow or Realtor.com listings for a specific zip code. Instead of just exporting raw data, it uses an LLM to evaluate the listing descriptions and flag properties that have "motivated seller" language, "fixer-upper" potential, or high rental yield indicators, exporting a ranked CSV of investment opportunities.

## 2. Core Features & Capabilities
- **Headless Scraping:** Uses Playwright/Selenium to bypass basic bot-protection on real estate sites.
- **LLM Evaluation:** Passes the property description to the AI to score it on a 1-10 "Investment Potential" scale based on keywords like "must sell", "as-is", or "recent renovations".
- **Data Structuring:** Outputs a clean Pandas DataFrame containing Price, SqFt, Link, and AI_Score.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Headless browser automation + LLM.
- **Dependencies:** `playwright`, `beautifulsoup4`, `pandas`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
Real_Estate_AI_Scraper/
├── Real_Estate_AI_Scraper_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── scraper.py
│   ├── ai_evaluator.py
│   └── main_pipeline.py
└── tests/
    ├── __init__.py
    └── test_scraper.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Data Analytics" style. Includes a "White-Hat Educational Disclaimer" strictly advising against aggressive scraping.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init Real Estate Scraper`.
  - **Commit 2:** Message: `Implement Playwright stealth scraping`.
  - **Commit 3:** Message: `Add LLM investment scoring and Pandas export`.

## 5. Security & Edge Cases
- **CAPTCHA Blocks:** Real estate sites block scrapers quickly. The Playwright instance MUST use stealth plugins and randomized delays. If blocked, it should gracefully save whatever data it has collected so far rather than crashing.
