# Real Estate AI Scraper

A Data Analytics pipeline that scrapes real estate listings and uses OpenAI to score them based on "motivated seller" language, outputting a ranked CSV of investment opportunities.

## Features
- **Headless Stealth Scraping:** Employs Playwright (and optionally `playwright-stealth`) to bypass basic anti-bot measures on real estate sites.
- **Graceful Failure:** If the scraper encounters a CAPTCHA, it gracefully saves all data collected up to that point.
- **LLM Evaluator:** Evaluates listing descriptions to find high-potential fixer-uppers (1-10 scale).
- **Pandas Export:** Outputs a structured CSV file sorted by the highest AI investment score.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```
3. Set your `OPENAI_API_KEY` in a `.env` file or environment variables.

## Usage
Run the pipeline via CLI:
```bash
python -m src.main_pipeline --zipcode 90210 --output results.csv
```

> **White-Hat Educational Disclaimer:** This tool is for educational purposes. Aggressive scraping of real estate platforms violates their Terms of Service. Always use respectfully, respect `robots.txt`, and avoid hammering servers with concurrent requests.
