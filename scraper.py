import requests
from bs4 import BeautifulSoup
import json
import csv
import time
import random

URL      = "https://news.ycombinator.com"
HEADERS  = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}
MAX_RESULTS = 30

def scrape():
    print("Web Scraper — Project 8 of 25")
    print("-" * 40)
    print(f"Target: {URL}")
    print("-" * 40)
    try:
        time.sleep(random.uniform(1, 2))
        response = requests.get(URL, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        elements = soup.find_all("span", class_="titleline")
        elements = elements[:MAX_RESULTS]
        results = []
        for i, el in enumerate(elements, 1):
            text = el.get_text(strip=True)
            link_tag = el.find("a")
            link = link_tag["href"] if link_tag else "N/A"
            if link.startswith("item?"):
                link = f"https://news.ycombinator.com/{link}"
            results.append({"id": i, "title": text, "link": link})
            print(f"{i}. {text}")
        print("-" * 40)
        print(f"Scraped {len(results)} articles!")
        with open("results.json", "w") as f:
            json.dump(results, f, indent=2)
        with open("results.txt", "w") as f:
            for r in results:
                f.write(f"{r['id']}. {r['title']}\n   {r['link']}\n\n")
        with open("results.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["id", "title", "link"])
            w.writeheader()
            w.writerows(results)
        print("Saved to results.json, results.txt, results.csv")
    except requests.exceptions.ConnectionError:
        print("Connection failed. Check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    scrape()
