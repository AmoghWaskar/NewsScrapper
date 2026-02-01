# News Article Scraper - How It Works

This project is a **web-based news article scraper** built using **Streamlit** and **Selenium**.  
It can extract the **title**, **published date**, and **main content** from news articles on websites like **NYTimes, CNN, and BBC**.

---

## How the App Works

1. **User Interface (Streamlit)**  
   - When you run the app with:
     ```bash
     streamlit run news_scraper_ui.py
     ```
   - You see a simple input box to enter a news article URL.
   - There is a **Scrape Article** button to start scraping.

2. **Browser Automation (Selenium)**  
   - When you click **Scrape Article**, Selenium launches a **headless Chrome browser**.
   - This allows the app to **load JavaScript** and **bypass simple bot-blocking** on sites like NYTimes.
   - The app waits until the **headline element** is loaded before scraping.

3. **Parsing Article Content (BeautifulSoup)**  
   - After the page loads, the HTML is passed to **BeautifulSoup**.
   - The app looks for:
     - **Title**: `h1[data-testid='headline']` for NYTimes
     - **Published date**: `<time>` tag
     - **Content**: paragraphs inside `section[name='articleBody']`
   - For other sites (CNN, BBC), it falls back to general `<p>` tags with enough text length.

4. **Displaying the Result**  
   - Title, date, and article content are displayed in **Streamlit**.
   - Article content is shown in a scrollable text area for easy reading.

---

## Notes

- **Supported sites**: NYTimes, CNN, BBC.  
- **Blocked sites**: Reuters and some paywalled sites. The app will show an error message for those.  
- Only **publicly visible content** is scraped — no login or paywall bypass.  
- Uses **Selenium** for JS-heavy pages and **Streamlit** for a simple user interface.

---

## Example Workflow

1. Open the app:

```bash
streamlit run news_scraper_ui.py
https://edition.cnn.com/travel/article/scenic-airport-landings-2020/index.html
