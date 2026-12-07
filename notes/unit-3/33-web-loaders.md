# Web Loaders

> Unit 3 · Chat with Your Data (RAG) · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/web-loaders/)

## Getting Data from Websites

Our goal now: download data from online websites, and turn it into Documents. LangChain has several web loaders. These are the main three. Start with `WebBaseLoader`, and use the others only when a page needs them.

| Loader | Use it for | It gives |
|---|---|---|
| `WebBaseLoader` | one normal page, or a list of pages | one Document for each address |
| `RecursiveUrlLoader` | a website: the start page and the pages it links to | one Document for each page found |
| `PlaywrightURLLoader` | pages that JavaScript builds | one Document for each address |

> **Every loader returns a list of Documents.** One address gives one Document. If a loader follows links, every page it reaches is its own Document, so you get many Documents in the list.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/web-loaders/).

## BeautifulSoup: HTML to Plain Text

> **Definition.** **BeautifulSoup** converts an HTML page into plain text. A web page arrives as HTML, which is code full of tags. We need only the text, so the loader removes the tags with BeautifulSoup.

```text
from bs4 import BeautifulSoup
```

> You import it from `bs4`:

> **WebBaseLoader uses it for you** inside. You write BeautifulSoup yourself only in the `extractor` of `RecursiveUrlLoader`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/web-loaders/).

## WebBaseLoader: One Page, or a List of Pages

> **Definition.** **WebBaseLoader** downloads a web page and gives back its text as a **Document**, one Document for each address.

| You look at | You see |
|---|---|
| `len(static_docs)` | 2 (two addresses give two Documents) |
| `len(doc.page_content)` | 2075 characters for page 1, and 3858 for page 2 |
| `doc.metadata` | `source` (the address), `title` (`'Quotes to Scrape'`) and `language` (`'en'`) |

> **It reads only the HTML the server sends.** Text that JavaScript adds later is missing. The Playwright loader fixes that.

> **The whole page comes back,** so menu words such as `Home` and `Sign in` are in the text too. The metadata has the `source` (the address) and the `title`.

> **A real run.** We loaded two pages of `https://quotes.toscrape.com`, a practice website made for this.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/web-loaders/).

## RecursiveUrlLoader: A Website and Its Linked Pages

> **Definition.** **RecursiveUrlLoader** is a crawler. It starts at one page, follows the links on it, and loads every page it reaches. Each page becomes one Document.

> **max_depth** is how many levels of links to follow. In the picture, `max_depth=1` loads only the start page. `max_depth=2` also loads the pages it links to. `max_depth=3` goes one level further. The code at the end uses 2.

> **prevent_outside=True** keeps the crawler on the same website. The link to another site in the picture is not followed.

> **extractor** decides what text to keep from each page. Without it, each Document is raw HTML, such as `<h1>Welcome</h1><p>Hello</p>`. With it, you get plain text. In the code it is a one-line function: it takes the page's HTML and returns plain text, using BeautifulSoup.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/web-loaders/).

## PlaywrightURLLoader: Pages Built by JavaScript

> **Definition.** **PlaywrightURLLoader** loads a page with a **headless browser**: a real web browser that runs in the background, without a screen. The page's JavaScript runs, and then the loader reads the finished page.

> **The problem:** many websites send an empty frame and a JavaScript script. A browser runs the script, and the content appears. `WebBaseLoader` is not a browser, so it never runs the script and misses the content. Example: on a practice page built this way, it returned only 161 characters and none of the quotes.

> `remove_selectors` deletes the `header`, `footer` and `nav` parts before the text is read.

> You do not write JavaScript: the website already has it.

> **It is costly:** the browser runs on your own computer, so it uses your computer's memory (RAM) and processor. Use it only when a simple loader misses the content.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/web-loaders/).

## The Code

The code of the three loaders. Pick a tab. Each tab shows what to install first.

**WebBaseLoader**

```bash
pip install langchain-community beautifulsoup4
```

```python
from langchain_community.document_loaders import WebBaseLoader

urls = [
    "https://quotes.toscrape.com/",
    "https://quotes.toscrape.com/page/2/",
]
static_loader = WebBaseLoader(urls)
static_docs = static_loader.load()

print(len(static_docs))
for doc in static_docs:
    print(doc.metadata["source"], len(doc.page_content))
```

*One address gives one Document. This list has two addresses, so it gives two Documents.*

**RecursiveUrlLoader**

```bash
pip install langchain-community beautifulsoup4
```

```python
from bs4 import BeautifulSoup
from langchain_community.document_loaders import RecursiveUrlLoader

crawler_loader = RecursiveUrlLoader(
    url="https://docs.python.org/3/tutorial/index.html",
    max_depth=2,
    extractor=lambda html: BeautifulSoup(html, "html.parser").get_text(strip=True),
    prevent_outside=True
)
crawled_docs = crawler_loader.load()

print(len(crawled_docs))
```

*It starts at one page and follows the links. Every page it reaches is one Document.*

**PlaywrightURLLoader**

```bash
pip install langchain-community playwright unstructured
```

```python
from langchain_community.document_loaders import PlaywrightURLLoader

dynamic_loader = PlaywrightURLLoader(
    urls=["https://quotes.toscrape.com/js/"],
    remove_selectors=["header", "footer", "nav"]
)
dynamic_docs = dynamic_loader.load()

print(len(dynamic_docs))
```

*A headless browser runs the JavaScript of the page first. Then the loader reads the finished page.*

Docs

[LangChain: document loaders](https://docs.langchain.com/oss/python/integrations/document_loaders/index)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/web-loaders/).
