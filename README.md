# Real Estate AI Scraper: Motivated Seller Scoring Sketch

A Python sketch of investor listing screening: open a property search page with Playwright, parse listing cards, score seller language with a model prompt, and export a ranked CSV. The pipeline shape is right. The evidence feeding the score is not yet.

Write-up with honest limits: https://muhammadrauf.com/real-estate-ai-scraper-motivated-seller-score/

## Honest scope first

This is an educational sketch, not an investment shortlist. Read this before calling any row in the CSV.

- The listing description is never extracted. The scraper stores a placeholder, and the pipeline replaces it for every listing with one invented sentence about a cozy home, TLC, as-is condition, and a motivated seller. Every score describes that imaginary house, and the ranking is noise.
- Address, beds, baths, days on market, price history, and status are never collected. Price stays raw card text or N/A, never a number, so price per square foot cannot be computed. Square feet is guessed by splitting the details line.
- Rental yield is named in the prompt with no inputs: no rent, tax, insurance, HOA, repair budget, after repair value, or comparables.
- Collection uses a spoofed user agent and a stealth plugin with no robots or terms check in code, one page only, no scrolling, pagination, or deduplication. Property portals generally prohibit scraping. Use a permitted API, licensed feed, MLS access, or public records instead.
- Graceful failure saves nothing: a blocked or empty first page returns no listings, the pipeline writes no CSV, and the exit status still looks like success. Blocked, empty, broken selectors, and wrong zipcode are indistinguishable.
- No run history, timestamps, or stable listing identity, so new, price cut, and removed listings between runs are invisible.
- The model client is constructed before the key check, so a clean machine with no key can raise before the default score path. The single test repeats that order. Missing key scores 5, failed calls score 0, both ranked beside genuine scores.
- Returned scores are never checked against the 1 to 10 range, reasons are unvalidated, and real listing text pasted into the prompt could try to steer its own score. Calls are sequential with no timeout, retry, batching, or cost cap, on an older hardcoded model.
- Requirements are unpinned and the test runner is missing from them. Setup examples use placeholders only, never real secrets.

## What is in the code

- Scraper: Playwright search page, card parsing for price text, link, and a square footage guess, placeholder description.
- Evaluator: one model prompt scoring fixer upper, motivated seller, and yield language from 1 to 10, JSON score and reason.
- Main pipeline: command line zipcode and output path, invented description substitution, score sort, pandas CSV export.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Real-Estate-AI-Scraper.git
cd Real-Estate-AI-Scraper
pip install -r requirements.txt
playwright install chromium
python -m src.main_pipeline --zipcode 90210 --output results.csv
```

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

Use placeholders only in documentation, never a real secret or key. Listing text leaves your machine in the model request when a key is set.

## Testing

One test checks that the no key path returns a score of 5. It does not test description extraction, score range validation, parsing, or the CSV, and it constructs the evaluator before clearing the key. The test runner is missing from requirements.

No property site, browser, dependency, or model was run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Permitted data source first: official API, licensed feed, MLS access, or public records, terms honoured.
2. Real evidence per listing: address, numeric price, beds, baths, area, days on market, price history, status, full description.
3. No description means score unknown, marked in the output, no model call. Never invent seller language.
4. Visible signals before one blended score: quoted motivation phrases, price per square foot, days on market, price cuts.
5. Validate score range and reason, report failure as failure, key check before client construction, timeout, retry, batching, cost cap, hostile listing text handling.
6. Run history with timestamps and stable identity, new and price cut reporting, loud distinct failures with real exit codes.

## Disclaimer

Respect platform terms, robots rules, rate limits, and seller privacy. Prefer official APIs and licensed feeds. Never present a score calculated from invented text as property diligence, and never make an offer from this sketch output.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Missing evidence stays marked unknown, and no score ships without the text it was calculated from.

## License

MIT, see [LICENSE](LICENSE).
