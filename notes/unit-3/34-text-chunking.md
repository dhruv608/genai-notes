# Text Chunking

> Unit 3 · Chat with Your Data (RAG) · Lesson 9  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/text-chunking/)

## What Is Chunking?

> **Definition.** **Chunking** means cutting a long text into small pieces called **chunks**. Each chunk is embedded and stored on its own.

> **Input:** a long text, such as a PDF, a web page or a file. **Output:** many short chunks. Each one is a Document, with the metadata of its source.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/text-chunking/).

## Text Splitters: Four Kinds

> **Definition.** A **text splitter** is the LangChain object that does the cutting. You create it, and then call a method on it. LangChain has several, in four kinds.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/text-chunking/).

## RecursiveCharacterTextSplitter: The Best Choice

It cuts at natural places, always in the same order.

> **Recursive** means: if a piece is still too big, try the next separator. So paragraphs and sentences stay whole wherever they can.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/text-chunking/).

## Chunk Size and Chunk Overlap

> **Definition.** Two settings control the chunks. **Chunk size** is how big each chunk is. **Chunk overlap** is how much of the end of a chunk is repeated at the start of the next one.

> **Chunk size** is how big each chunk is, counted in characters.

> **Chunk overlap** is how many characters are repeated. The end of one chunk appears again at the start of the next, so a sentence cut in between is not lost.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/text-chunking/).

## Two Ways to Split

A text splitter has two methods. They differ in what you give it, and in what you get back.

> **For a file from a loader, use split_documents.** Each chunk keeps its page, so later we know where it came from.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/text-chunking/).

Docs

[LangChain: recursive text splitter](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter)

[LangChain: all text splitters](https://docs.langchain.com/oss/python/integrations/splitters)

## The Code

The code of the two methods. Pick a tab. Each tab shows what to install first.

**split_text**

```bash
pip install langchain-text-splitters
```

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=40,
    separators=["\n\n", "\n", " ", ""]
)

raw_string = """
Generative AI is transforming modern software engineering.
Developers build agents and RAG pipelines using LangChain and LCEL.
Text Splitters break large text into smaller, manageable chunks.
This prevents context window overflow and improves search precision.
"""

string_chunks = splitter.split_text(raw_string)

print(string_chunks)
print(len(string_chunks))
```

*A string in, a list of strings out. This text is shorter than 300 characters, so we get 1 chunk.*

**split_documents**

```bash
pip install langchain-text-splitters langchain-community pypdf
```

```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=40,
    separators=["\n\n", "\n", " ", ""]
)

loader = PyPDFLoader("data/iitd_ug_rules.pdf")
docs = loader.load()

docs_chunks = splitter.split_documents(docs)

print(docs_chunks[0].metadata)
print(len(docs_chunks))
```

*Documents in, smaller Documents out. The 30 pages of the IIT Delhi PDF give 340 chunks. Each chunk keeps the metadata of its page.*

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/text-chunking/).
