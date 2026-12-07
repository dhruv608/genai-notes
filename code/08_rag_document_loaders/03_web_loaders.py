from dotenv import load_dotenv
load_dotenv()

from bs4 import BeautifulSoup
from langchain_community.document_loaders import WebBaseLoader, RecursiveUrlLoader, PlaywrightURLLoader

static_loader = WebBaseLoader("https://quotes.toscrape.com/")
static_docs = static_loader.load()

print("1. WebBaseLoader Docs Loaded:", len(static_docs))
print("Metadata:", static_docs[0].metadata)

crawler_loader = RecursiveUrlLoader(
    url="https://docs.python.org/3/tutorial/index.html",
    max_depth=2,
    extractor=lambda html: BeautifulSoup(html, "html.parser").get_text(strip=True),
    prevent_outside=True
)
crawled_docs = crawler_loader.load()

print("2. RecursiveUrlLoader Docs Crawled:", len(crawled_docs))

dynamic_loader = PlaywrightURLLoader(
    urls=["https://quotes.toscrape.com/js/"],
    remove_selectors=["header", "footer", "nav"]
)
dynamic_docs = dynamic_loader.load()

print("3. PlaywrightURLLoader Docs Loaded:", len(dynamic_docs))

# pip install langchain-community beautifulsoup4 playwright unstructured python-dotenv   (then run once: playwright install chromium)
