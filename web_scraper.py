# ============================================
# TASK 1: Web Scraping — Books Data
# ============================================

import requests
from bs4 import BeautifulSoup
import pandas as pd

# ---- STEP 1: Create empty lists to store data ----
titles = []
prices = []
ratings = []
availability = []

# ---- STEP 2: Loop through multiple pages ----
# The website has 50 pages, we'll scrape first 5

for page_num in range(1, 6):  # pages 1 to 5
    
    # Build the URL for each page
    url = f"http://books.toscrape.com/catalogue/page-{page_num}.html"
    
    # Send a request to the website
    response = requests.get(url)
    
    # Check if request was successful (200 = OK)
    print(f"Page {page_num} — Status: {response.status_code}")
    
    # ---- STEP 3: Parse the HTML ----
    soup = BeautifulSoup(response.text, "html.parser")
    
    # ---- STEP 4: Find all book containers ----
    # Each book is inside an <article class="product_pod"> tag
    books = soup.find_all("article", class_="product_pod")
    
    # ---- STEP 5: Extract data from each book ----
    for book in books:
        
        # Extract TITLE
        title = book.find("h3").find("a")["title"]
        titles.append(title)
        
        # Extract PRICE
        price = book.find("p", class_="price_color").text
        prices.append(price)
        
        # Extract RATING (stored as word: One, Two, Three...)
        rating_word = book.find("p", class_="star-rating")["class"][1]
        ratings.append(rating_word)
        
        # Extract AVAILABILITY
        avail = book.find("p", class_="availability").text.strip()
        availability.append(avail)

# ---- STEP 6: Save all data into a DataFrame ----
df = pd.DataFrame({
    "Title": titles,
    "Price": prices,
    "Rating": ratings,
    "Availability": availability
})

# ---- STEP 7: Display first 5 rows ----
print("\n✅ Scraping Complete!")
print(df.head())

# ---- STEP 8: Save to CSV file ----
df.to_csv("books_data.csv", index=False)
print(f"\n📁 Data saved! Total books scraped: {len(df)}")