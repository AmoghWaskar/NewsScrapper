import streamlit as st
import time
from bs4 import BeautifulSoup

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


st.set_page_config(
    page_title="News Article Scraper",
    layout="wide"
)

st.title("News Article Scraper")
st.write("Enter a news article URL to extract title, date, and content.")

url = st.text_input(
    "Article URL",
    placeholder="https://www.nytimes.com/2020/09/02/opinion/remote-learning-coronavirus.html"
)


def scrape_article(url):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.get(url)
    time.sleep(6)  #allow JS + consent to load

    soup = BeautifulSoup(driver.page_source, "html.parser")
    driver.quit()

    #TITLE
    title = "Not found"
    title_tag = soup.find("h1")
    if title_tag:
        title = title_tag.get_text(strip=True)

    #DATE
    published_date = "Not found"
    time_tag = soup.find("time")
    if time_tag:
        published_date = time_tag.get_text(strip=True)

    #-------- CONTENT --------
    content_paragraphs = []

    article_section = soup.find("section", {"name": "articleBody"})
    if article_section:
        for p in article_section.find_all("p"):
            text = p.get_text(strip=True)
            if len(text) > 50:
                content_paragraphs.append(text)
    else:
        # fallback for other sites
        for p in soup.find_all("p"):
            text = p.get_text(strip=True)
            if len(text) > 80:
                content_paragraphs.append(text)

    content = "\n\n".join(content_paragraphs)

    return title, published_date, content


if st.button("Scrape Article"):
    if not url:
        st.warning("Please enter a valid article URL.")
    else:
        with st.spinner("Scraping article..."):
            try:
                title, date, content = scrape_article(url)

                st.subheader("Title")
                st.write(title)

                st.subheader("Published Date")
                st.write(date)

                st.subheader("Article Content")
                st.text_area(
                    "Content",
                    content,
                    height=450
                )

            except Exception as e:
                st.error(f"Scraping failed: {e}")
