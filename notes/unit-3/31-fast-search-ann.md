# Fast Search (ANN)

> Unit 3 · Chat with Your Data (RAG) · Lesson 6  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/fast-search-ann/)

## Why Do We Need ANN?

Searching a few thousand vectors is easy. Searching millions is the problem. Here is the story.

| Vectors stored (N) | Multiplications for ONE question (N × 1,536) | Feeling |
|---|---|---|
| 10,000 | 15,360,000 | a moment |
| 1,000,000 | 1,536,000,000 | slow |
| 100,000,000 | 153,600,000,000 | far too slow |

> **Big O: the work grows in a straight line with N.** This is called **flat** or **brute-force** search, and written O(N × d). It is exact, but it is paid on **every question**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

## What Is ANN?

ANN stands for **Approximate Nearest Neighbor**. Let us break the name into its words.

> **Recall** tells you how good an ANN index is: of the true top 10, how many did it find? A recall of 0.95 means 9 or 10 of them. You can trade speed for recall with the index settings.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

## The Families of ANN Algorithms

There are dozens of ANN algorithms. You do not need to learn them all. They fall into **five families**, and each family uses one main trick.

| Family | The trick | A picture | Algorithms |
|---|---|---|---|
| **Groups** | Sort the vectors into groups. Search only the nearest groups. | Books sorted into sections | IVF |
| **Graphs** | Link each vector to its neighbours. Walk from link to link toward the question. | A road network | HNSW, DiskANN |
| **Compression** | Store a smaller copy of each vector, so more fit in memory and scoring is faster. | A short summary instead of the whole book | PQ, ScaNN (ScaNN also uses groups) |
| **Hashing** | Give similar vectors the same label. Search only the matching label. | Same postcode, same area | LSH |
| **Trees** | Cut the space in two, again and again, like a game of twenty questions. | Twenty questions | Annoy |

> **We explain three in detail:** IVF (groups), HNSW (graphs) and PQ (compression). For the others, know the name and the trick. Real systems often mix families, for example IVF together with PQ. A library such as FAISS gives you several of these, ready made.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

## IVF: Search Only the Right Section

IVF stands for **Inverted File**. Before the picture, let us see what the name means.

| Centre (one group) | Its list of vectors |
|---|---|
| Centre A | `vector 1, vector 4, vector 9, …` |
| Centre B | `vector 2, vector 5, vector 8, …` |
| Centre C | `vector 3, vector 6, vector 7, …` |

> **The catch:** if the true closest vector sits in a cluster you did not open, you miss it. A question near the edge of two clusters is the risky case.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

How are the groups made? With a simple method called **k-means**. Say we have 100,000 vectors and want 100 groups.

> **The groups do not become equal in size.** The goal is not equal groups. The goal is that each centre sits in the middle of its own group.

> **Why this is fast:** with 100 groups of about 1,000 vectors each, a search compares the question with the 100 centres, then with one group of about 1,000. That is about 1,100 comparisons instead of 100,000.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

## HNSW: A Graph with Highways

HNSW stands for **Hierarchical Navigable Small World**. It is the most widely used ANN method, and the one Chroma uses.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

HNSW has three settings you will meet in the docs.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

## PQ: Make Each Vector Smaller

PQ stands for **Product Quantization**. It does not choose where to search. It makes every vector smaller, so more of them fit in memory and scoring is faster.

> **PQ is often used with IVF.** IVF picks the groups to search, and PQ makes the scoring inside them cheap. The combination is called IVF-PQ. The price of PQ is a small loss of accuracy.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

## Other Ideas to Know

There are more ways to speed up search. You do not need all the details now, but you should know the names.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

## In Chroma

Your code uses Chroma. Here is what it does for you.

```text
vector_store = Chroma.from_documents(documents=doc_chunks,
    embedding=embeddingModel,
    persist_directory=DB_DIR,
    collection_name=COLLECTION_NAME)

retrieved_docs= vector_store.similarity_search(query=user_question,k=3)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

Docs

[Chroma: configure collections](https://docs.trychroma.com/docs/collections/configure)

[LangChain Embeddings](https://reference.langchain.com/python/langchain_core/embeddings/embeddings/Embeddings)

## Quick Revision

The whole lesson on one page.

> **Store the chunk too.** The vector finds the chunk. The chunk text goes to the LLM.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/fast-search-ann/).
