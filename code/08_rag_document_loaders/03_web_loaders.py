from dotenv import load_dotenv
load_dotenv()

from bs4 import BeautifulSoup
from langchain_community.document_loaders import WebBaseLoader, RecursiveUrlLoader, PlaywrightURLLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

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

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

web_chunks = splitter.split_documents(static_docs)

print(f"Total Chunks Created: {len(web_chunks)}")
print("Chunk 1 Metadata (URL & Title Preserved):", web_chunks[0].metadata)
print("Chunk 1 Content Preview:\n", web_chunks[0].page_content[:200])
