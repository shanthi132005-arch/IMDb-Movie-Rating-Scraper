import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

def imdb_top250_scraper(headless=True):
   # Chrome options
   
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    # New IMDb Top 250 URL
    url = "https://www.imdb.com/chart/top/"
    driver.get(url)
    time.sleep(3)  # wait for content to load

    movies = []

    # New selector for movie cards

    rows = driver.find_elements(By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")

    for rank, row in enumerate(rows, start=1):
        try:
            # Movie title
            title = row.find_element(By.CSS_SELECTOR, "h3.ipc-title__text").text

            # Release year (optional element, sometimes missing)
            try:
                year = row.find_element(By.CSS_SELECTOR, "span.cli-title-metadata-item").text
            except:
                year = "N/A"

            # IMDb rating
            try:
                rating = row.find_element(By.CSS_SELECTOR, "span.ipc-rating-star--rating").text
            except:
                rating = "N/A"

            movies.append({
                "Rank": rank,
                "Title": title,
                "Year": year,
                "IMDb Rating": rating
            })
            print(f"Scraped: {title} ({year}) - {rating}")
        except Exception as e:
            print(f"Skipped a row due to error: {e}")

    driver.quit()

    # Save results
    df = pd.DataFrame(movies)
    df.to_csv("IMDb_Top_250.csv", index=False, encoding="utf-8")
    print("Done! Data saved to IMDb_Top_250.csv")

if __name__ == "__main__":
    imdb_top250_scraper(headless=False)  # Change to True for headless mode
