from dotenv import load_dotenv
load_dotenv()

from bs4 import BeautifulSoup
from langchain_community.document_loaders import WebBaseLoader, RecursiveUrlLoader, PlaywrightURLLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


# ====================================================================
# 1. WebBaseLoader: Static Webpage Loader (Single or List of URLs)
# Requires: pip install beautifulsoup4
# ====================================================================
static_loader = WebBaseLoader("https://ximverse.com")
static_docs = static_loader.load()

print("1. WebBaseLoader Docs Loaded:", len(static_docs))
print("Metadata:", static_docs[0].metadata)


# ====================================================================
# 2. RecursiveUrlLoader: Web Crawler (Crawls sub-links up to max_depth)
# Requires: pip install beautifulsoup4
# ====================================================================
crawler_loader = RecursiveUrlLoader(
    url="https://docs.python.org/3/tutorial/index.html",
    max_depth=2,
    extractor=lambda html: BeautifulSoup(html, "html.parser").get_text(strip=True),
    prevent_outside=True # CRITICAL: Prevents crawler from leaving python.org domain!
)
crawled_docs = crawler_loader.load()

print("2. RecursiveUrlLoader Docs Crawled:", len(crawled_docs))


# ====================================================================
# 3. PlaywrightURLLoader: Headless Browser for Dynamic JavaScript / React
# Requires: pip install playwright && playwright install
# ====================================================================
dynamic_loader = PlaywrightURLLoader(
    urls=["https://quotes.toscrape.com/js/"],
    remove_selectors=["header", "footer", "nav"] # Strip navigation noise
)
dynamic_docs = dynamic_loader.load()

print("3. PlaywrightURLLoader Docs Loaded:", len(dynamic_docs))


# ====================================================================
# 4. Splitting Web Documents into Clean Semantic Chunks
# ====================================================================
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,        # Maximum characters per chunk
    chunk_overlap=50       # 50 characters overlap to preserve context
)

# Takes list[Document] -> Returns smaller list[Document] (Metadata preserved!)
web_chunks = splitter.split_documents(static_docs)

print(f"Total Chunks Created: {len(web_chunks)}")
print("Chunk 1 Metadata (URL & Title Preserved):", web_chunks[0].metadata)
print("Chunk 1 Content Preview:\n", web_chunks[0].page_content[:200])