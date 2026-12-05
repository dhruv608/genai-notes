# Document Loaders

> Unit 3 · Chat with Your Data (RAG) · Lesson 7  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/document-loaders/)

## What Is a Document?

> **Definition.** A **Document** is a small LangChain object that holds one piece of text. It has two parts: `page_content`, the text itself, and `metadata`, a dictionary with information about that text, such as where it came from.

```text
docs = [
    Document(
        metadata={'source': 'location of the file', 'page': 0},
        page_content='text of page 1 ...'),
    Document(
        metadata={'source': 'location of the file', 'page': 1},
        page_content='text of page 2 ...'),
]
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/document-loaders/).

## What Is a Document Loader?

> **Definition.** A **document loader** reads a source, such as a text file, a PDF or a web page, and gives back its text as a **list of Documents**.

```text
loader = SomeLoader(location)
docs = loader.load()
```

> **Every loader works the same way.** You give it the location of the source and call `.load()`. You always get a list of Documents, so the rest of the pipeline does not care where the text came from.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/document-loaders/).

## Types of Loaders

There is a loader for almost every kind of source. This table shows the common ones.

**TextLoader**

```bash
pip install langchain-community
```

```python
from langchain_community.document_loaders import TextLoader

txtLoader = TextLoader("data/sample_notes.txt", encoding="utf-8")
docs = txtLoader.load()

print(len(docs))
print(docs[0].metadata)
```

*One text file gives one Document. Always add encoding="utf-8". Without it, a file with Hindi or emoji can give an error on Windows.*

**PyPDFLoader**

```bash
pip install langchain-community pypdf
```

```python
from langchain_community.document_loaders import PyPDFLoader

pdfLoader = PyPDFLoader("data/iitd_ug_rules.pdf")
docs = pdfLoader.load()

print(len(docs))
print(docs[4].metadata["page"])
print(docs[4].metadata["page_label"])
```

*A PDF with 30 pages gives 30 Documents. One page is one Document.*

**CSVLoader**

```bash
pip install langchain-community
```

```python
from langchain_community.document_loaders import CSVLoader

csvLoader = CSVLoader("data/students.csv")
docs = csvLoader.load()

print(len(docs))
print(docs[0].page_content)
```

*A CSV with 3 rows gives 3 Documents. One row is one Document.*

Docs

[LangChain: document loaders](https://docs.langchain.com/oss/python/integrations/document_loaders/index)

[BaseLoader reference](https://reference.langchain.com/python/langchain-core/document_loaders/base/BaseLoader)

## What Is Encoding?

An encoding is the rule that turns the bytes in a file into characters. Read a file with the same rule it was saved with.

| Character | UTF-8 bytes | UTF-16 bytes |
|---|---|---|
| A | 1 | 2 |
| न (Hindi) | 3 | 2 |
| 中 (Chinese) | 3 | 2 |
| 😀 (emoji) | 4 | 4 |

| Setting | Match with the file | What we get |
|---|---|---|
| `TextLoader(path)` | No encoding given | Error. The default of this Windows computer cannot read Hindi. |
| `encoding="utf-8"` | Same as the file | नमस्ते दुनिया 😀 |
| `encoding="utf-16"` | Not the same as the file | Error: UTF-16 stream does not start with BOM |
| `encoding="latin-1"` | Not the same as the file | à¤¨à¤®à¤¸à¥ ... garbled text, no error |

> **8 and 16 are the size of one box, in bits.** They are not the number of languages. Both UTF-8 and UTF-16 can hold every language. A character takes one box or more.

> **One file, saved as UTF-8,** read with four settings. It holds Hindi and an emoji. A file saved as UTF-16 needs `encoding="utf-16"`, and `utf-8` then gives an error.

> **Why does UTF-16 exist?** It started when 16 bits looked like enough for every character. Windows, Java and JavaScript use it inside. On the web and in most files, UTF-8 won.

> **Most files are UTF-8.** Write `encoding="utf-8"` and it works for Hindi, English and emoji.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/document-loaders/).

## Loader Packages: Why We Install Them

A loader does not read every file format by itself. For each format, a pre-built package already does the hard work. The loader calls that package and puts the result into Documents.

| Loader | What does the reading | Install |
|---|---|---|
| `TextLoader` | plain Python can read a text file | nothing extra |
| `PyPDFLoader` | `pypdf`, a package that reads PDF files | `pip install pypdf` |
| `CSVLoader` | Python's built-in `csv` module | nothing extra |
| The loader classes themselves | `langchain-community`: the LangChain package that holds `TextLoader`, `PyPDFLoader` and `CSVLoader`. You import them from `langchain_community.document_loaders`. | `pip install langchain-community` |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/document-loaders/).

## PyPDFLoader: How It Works

A very common loader in RAG, because a lot of company knowledge sits in PDFs.

| You look at | You see |
|---|---|
| `len(docs)` | 30. The PDF has 30 pages, so 30 Documents. |
| `docs[0].page_content` | only 91 characters. It is the cover page: the title and the name of the institute. |
| `docs[0].metadata` | `source`, `page`, `page_label`, `total_pages` and some facts about the file, like who made it and when. |
| `docs[4].metadata["page"]` | `4` |
| `docs[4].metadata["page_label"]` | `'v'` |

> **Why one Document per page:** a page is a natural unit, and the page number in the metadata lets us tell the user which page an answer came from.

> **A real PDF.** This is the UG Programme Rules of IIT Delhi.

> **`page` and `page_label` are different.** `page` is the count the loader makes. It starts at 0. `page_label` is the number printed on the page, like `v` (a Roman number). So the fifth page has `page` 4 and `page_label` `v`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/document-loaders/).

## Check What You Loaded

A loader gives you Documents even when the text is bad. Look before you go on.

| Problem | What you see | Why |
|---|---|---|
| No text | `page_content` is empty | the PDF is a scan. Each page is a picture, and `pypdf` reads only text. |
| Garbage text | characters like `/K37/K2B/K32/K74` | the PDF has a font that `pypdf` cannot decode. We saw this in a real game-rulebook PDF. |

```text
print(len(docs))
print(docs[0].metadata)
print(docs[0].page_content[:200])
```

> **Look at it after every load.** Print three things. It takes a few seconds and saves a lot of trouble.

> **Two things can go wrong.** The loader does not stop. It gives you Documents, even when the text is no good.

> **What to do.** Try another copy of the PDF, or use an OCR tool for a scan. Do not go on to chunking until the text looks right. Bad text in means bad answers out.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/document-loaders/).

## Loading Methods: load and lazy_load

Every loader has the same methods. They give the same Documents, but they hand them over in different ways.

| Method | It gives | How it works | Use it when |
|---|---|---|---|
| `load()` | a list of Documents | reads everything first, then hands over the whole list | the source is a normal size |
| `lazy_load()` | a generator: one Document at a time | reads the next Document only when your loop asks for it | the source is very big, such as a PDF with thousands of pages, and you want to use little memory |

```text
for doc in loader.lazy_load():
    print(doc.metadata)
```

> **load() is built on lazy_load().** In the library, `load()` simply collects everything that `lazy_load()` gives into a list. So the Documents are the same. Only the way they arrive is different.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/document-loaders/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/document-loaders/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/document-loaders/).
