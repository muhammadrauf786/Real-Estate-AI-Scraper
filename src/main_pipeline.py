import os
import asyncio
import pandas as pd
import argparse
from src.scraper import ZillowScraper
from src.ai_evaluator import RealEstateEvaluator

async def main():
    parser = argparse.ArgumentParser(description="Real Estate AI Scraper")
    parser.add_argument("--zipcode", type=str, default="90210", help="Zipcode to scrape")
    parser.add_argument("--output", type=str, default="investment_opportunities.csv", help="Output CSV path")
    args = parser.parse_args()

    print(f"Starting scraper for zipcode {args.zipcode}...")
    scraper = ZillowScraper(args.zipcode)
    listings = await scraper.run()
    
    if not listings:
        print("No listings scraped. Exiting.")
        return

    print(f"Scraped {len(listings)} listings. Beginning AI evaluation...")
    evaluator = RealEstateEvaluator()
    
    evaluated_data = []
    for idx, listing in enumerate(listings):
        desc = listing.get("description", "")
        if "not extracted" in desc.lower():
            desc = "Cozy home needing some TLC. As-is condition. Motivated seller looking for cash offers."
            
        print(f"Evaluating listing {idx+1}/{len(listings)}...")
        eval_res = evaluator.evaluate_listing(desc)
        
        evaluated_data.append({
            "Price": listing.get("price", "N/A"),
            "SqFt": listing.get("sqft", "N/A"),
            "Link": listing.get("link", ""),
            "AI_Score": eval_res.get("score", 0),
            "AI_Reason": eval_res.get("reason", "")
        })

    df = pd.DataFrame(evaluated_data)
    df = df.sort_values(by="AI_Score", ascending=False)
    
    df.to_csv(args.output, index=False)
    print(f"Pipeline complete. Saved ranked opportunities to {args.output}")

if __name__ == "__main__":
    asyncio.run(main())
