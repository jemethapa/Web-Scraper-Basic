import urllib.request
import re

def simple_scrape(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            html = response.read().decode('utf-8')
            
            # Extract basic title using Regex
            title_match = re.search(r'<title>(.*?)</title>', html, re.IGNORECASE)
            title = title_match.group(1) if title_match else "No Data"
            
            print(f"Fetched URL: {url}")
            print(f"Page Title: {title}")
            print(f"HTML Content Length: {len(html)} characters")
    except Exception as e:
        print(f"Error scraping {url}: {e}")

if __name__ == "__main__":
    target_url = input("Enter URL to scrape (include http/https): ")
    simple_scrape(target_url)
