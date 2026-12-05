# Store and Search

> Unit 3 · Chat with Your Data (RAG) · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/store-and-search/)

## What the Vector Database Stores

A normal database stores text and numbers. A vector database also stores the **vector**, so we can search by meaning. But the vector alone is not enough, so each chunk is kept as one row with four parts.

| ID | Vector | Chunk text | Metadata |
|---|---|---|---|
| `chunk_001` | `[-0.0069, -0.053, 0.04 …]` | RAG combines a retriever with a generator … | `source: rag_paper.pdf, page: 3` |
| `chunk_002` | `[-0.0026, -0.053, 0.04 …]` | The main advantage is access to fresh knowledge … | `source: rag_paper.pdf, page: 4` |
| `chunk_003` | `[-0.0089, -0.043, 0.04 …]` | Retrieval reduces hallucination because … | `source: rag_paper.pdf, page: 4` |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/store-and-search/).

## Two Jobs: Store Once, Search Every Time

Using a vector database is two separate jobs. **Storing** happens once, when we load the documents. **Searching** happens every time a user asks a question.

> **Both jobs use the same embedding model.** Only then do the question and the chunks live in the same vector space, where we can compare them.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/store-and-search/).

## Searching, Step by Step

Let us follow one question from the start to the end.

> **Searching is a comparison of vectors.** The words of the question never meet the words of the chunks. Step 2 is the slow part when there are many vectors, and the third tab fixes it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/store-and-search/).

## Top-k: How Many Do You Want?

The search returns the **k** best chunks. In your code, `k=3` means three.

| Rank | Chunk | Similarity score |  |
|---|---|---|---|
| 1 | The main advantage is access to fresh knowledge … | 0.89 | returned |
| 2 | Retrieval reduces hallucination because … | 0.84 | returned |
| 3 | RAG combines a retriever with a generator … | 0.80 | returned |
| 4 | The encoder maps text to vectors … | 0.52 |  |
| 5 | Training used a large public corpus … | 0.31 |  |

```text
retrieved_docs= vector_store.similarity_search(query=user_question,k=3)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/store-and-search/).
