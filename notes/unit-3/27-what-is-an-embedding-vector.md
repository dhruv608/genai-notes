# What Is an Embedding Vector?

> Unit 3 · Chat with Your Data (RAG) · Lesson 2  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/what-is-an-embedding-vector/)

## 1. What Is an Embedding Vector?

An **embedding** is a list of numbers that stands for the **meaning** of a piece of text. It is also called a **vector**.

It is made by an **embedding model**. This is a ready-made program: you give it a chunk of text, and it gives you back one list of numbers. The same text always gives the same list, and texts with a similar meaning give similar lists.

We make these lists for all our chunks, store them, and later use them to find the chunks that match a question.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-an-embedding-vector/).

## 2. Example: Movies as Vectors

Let us see what "every number holds some meaning" looks like. Take three movie plots and give each a vector.

| Movie plot | action | romance | comedy | sci-fi |
|---|---|---|---|---|
| A superhero team fights an alien army | 0.90 | 0.10 | 0.30 | 0.80 |
| Astronauts fly through a wormhole to save humanity | 0.50 | 0.20 | 0.00 | 0.95 |
| Two strangers fall in love in Paris | 0.00 | 0.95 | 0.30 | 0.00 |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-an-embedding-vector/).

## 3. Why Do We Need It?

In RAG we have many chunks, and for every question we must find the chunk that **answers** it. The first idea is to match words. But people say the same thing in different words, so matching words picks the wrong chunk. An embedding lets the computer compare **meaning** instead.

| Chunk in the PDF | Words in common with the question | Close in meaning? |
|---|---|---|
| "The total income was 4.2 lakh." | none | yes, it answers the question |
| "The money transfer was done on Monday." | “money” | no, a different topic |
| "Paris is the capital of France." | none | no |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-an-embedding-vector/).

## 4. Who Makes It?

You do not make embeddings yourself. Companies and open-source projects build **embedding models**, and you use one of them.

| Embedding model | Made by | How you use it | Size of its vector (fixed for the model) |
|---|---|---|---|
| `all-MiniLM-L6-v2` | open source | on your computer | **384** |
| `mistral-embed` | Mistral AI | API | **1,024** |
| `text-embedding-3-small` | OpenAI | API | **1,536** |
| `text-embedding-3-large` | OpenAI | API | **3,072** |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-an-embedding-vector/).
