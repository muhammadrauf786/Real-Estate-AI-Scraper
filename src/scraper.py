import os
import time
import random
import asyncio
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright
try:
    from playwright_stealth import stealth_async
except ImportError:
    stealth_async = None

class ZillowScraper:
    def __init__(self, zipcode):
        self.zipcode = zipcode
        self.base_url = f"https://www.zillow.com/homes/{zipcode}_rb/"
        self.listings = []

    async def _scrape_page(self, page):
        html = await page.content()
        soup = BeautifulSoup(html, 'html.parser')
        
        cards = soup.select('article.list-card, article[role="presentation"]')
        for card in cards:
            try:
                price_elem = card.select_one('[data-test="property-card-price"]')
                price = price_elem.text if price_elem else "N/A"
                
                link_elem = card.select_one('a.property-card-link')
                link = link_elem['href'] if link_elem else ""
                if link and link.startswith('/'):
                    link = "https://www.zillow.com" + link
                    
                info_elem = card.select_one('.list-card-details, ul[data-test="property-card-details"]')
                sqft = "N/A"
                if info_elem:
                    text = info_elem.text.lower()
                    if "sqft" in text:
                        parts = text.split("sqft")[0].split()
                        sqft = parts[-1] if parts else "N/A"
                        
                desc = "Description not extracted. Link: " + link
                
                self.listings.append({
                    "price": price,
                    "sqft": sqft,
                    "link": link,
                    "description": desc 
                })
            except Exception as e:
                print(f"Skipping a card due to parsing error: {e}")

    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
            )
            page = await context.new_page()
            
            if stealth_async:
                await stealth_async(page)
            
            print(f"Navigating to {self.base_url}...")
            try:
                await page.goto(self.base_url, timeout=60000)
                await page.wait_for_selector('article', timeout=15000)
                await asyncio.sleep(random.uniform(2, 5))
                await self._scrape_page(page)
            except Exception as e:
                print(f"Scraping interrupted or blocked. Saving collected data... Error: {e}")
            finally:
                await browser.close()
                
        return self.listings

if __name__ == "__main__":
    scraper = ZillowScraper("90210")
    results = asyncio.run(scraper.run())
    print(f"Found {len(results)} listings.")
