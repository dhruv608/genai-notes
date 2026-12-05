# Measuring Similarity

> Unit 3 · Chat with Your Data (RAG) · Lesson 5  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/measuring-similarity/)

## Three Ways to Score Similarity

To find the best chunk we need a **score**: one number that says how similar two vectors are. There are three common ways. Look at two vectors as arrows from the same point.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/measuring-similarity/).

## Cosine Similarity

Cosine looks only at the **angle** between two arrows. The length of the arrows does not matter.

| Chunk | Vector | Points, compared with the question (0.6, 0.8) | Cosine |
|---|---|---|---|
| Chunk 1 | `[0.8, 0.6]` | the same way | **0.96** |
| Chunk 2 | `[-0.6, 0.8]` | almost sideways | **0.28** |
| Chunk 3 | `[0.8, -0.6]` | exactly sideways | **0** |
| Chunk 4 | `[-0.8, -0.6]` | the opposite way | **-0.96** |
| Chunk 1, twice as long | `[1.6, 1.2]` | the same way, but longer | **0.96** |

> **Length does not matter.** Make b twice as long, b = (4, 4), and the cosine is still **0.894**. Only the direction counts. That is why cosine is the favourite for text.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/measuring-similarity/).

## Dot Product

The dot product multiplies the two vectors number by number and adds it up. It looks at the angle **and** the length.

| Chunk | Vector | Points, compared with the question (0.6, 0.8) | Dot product |
|---|---|---|---|
| Chunk 1 | `[0.8, 0.6]` | the same way | **0.96** |
| Chunk 2 | `[-0.6, 0.8]` | almost sideways | **0.28** |
| Chunk 3 | `[0.8, -0.6]` | exactly sideways | **0** |
| Chunk 4 | `[-0.8, -0.6]` | the opposite way | **-0.96** |
| Chunk 1, twice as long | `[1.6, 1.2]` | the same way, but longer | **1.92** |

> **The link to cosine:** if both vectors have length 1, the lengths in the cosine formula are 1 and 1, so **dot product = cosine**. Normalized embeddings make the dot product a fast way to compute cosine.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/measuring-similarity/).

## Euclidean Distance

The straight-line distance between the tips of the two arrows. Smaller means closer.

| Chunk | Vector | Points, compared with the question (0.6, 0.8) | Distance |
|---|---|---|---|
| Chunk 1 | `[0.8, 0.6]` | the same way | **0.28** |
| Chunk 2 | `[-0.6, 0.8]` | almost sideways | **1.20** |
| Chunk 3 | `[0.8, -0.6]` | exactly sideways | **1.41** |
| Chunk 4 | `[-0.8, -0.6]` | the opposite way | **1.98** |
| Chunk 1, twice as long | `[1.6, 1.2]` | the same way, but longer | **1.08** |

> **The link to cosine:** for vectors of length 1, `distance² = 2 − 2 × cosine`. So the smaller the distance, the bigger the cosine. Same order.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/measuring-similarity/).

## Which One Should You Use?

For normalized embeddings, all three give the **same ranking**.

| Chunk | Cosine (bigger is closer) | Dot product (bigger is closer) | Distance (smaller is closer) |
|---|---|---|---|
| Chunk A | 0.995 | 0.995 | 0.098 |
| Chunk B | 0.745 | 0.745 | 0.714 |
| Chunk C | -0.167 | -0.167 | 1.528 |

> **Same order: Chunk A, then Chunk B, then Chunk C.** All three rank the chunks the same way, because the vectors are normalized. Only the numbers look different.

> **Which one for you?** Use the one your embedding model's docs recommend. Many embedding APIs return vectors of length 1 (OpenAI says so in its Embeddings FAQ), and for those, all three give the same ranking.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/measuring-similarity/).

## Where Do You Set It?

So far we only compared the three ways. In a real project you choose one when you create the collection in your vector database. Every vector database has this setting, but each one gives it a different name.

| Vector database | Name of the setting | How you write it | Choices |
|---|---|---|---|
| **Chroma** | `space` | `configuration={"hnsw": {"space": "cosine"}}` when the collection is created | `cosine`, `ip` (dot product), `l2` (the default) |
| **Pinecone** | `metric` | `create_index(…, metric="cosine", …)` | `cosine` (the default), `dotproduct`, `euclidean` |
| **Qdrant** | `distance` | `VectorParams(size=1536, distance=Distance.COSINE)` | `COSINE`, `DOT`, `EUCLID`, `MANHATTAN` |

> **Same idea, three names.** `space` is only the name Chroma gives to this setting. It is not a Python or LangChain word. Pinecone calls it `metric` and Qdrant calls it `distance`. It tells the database which of the three ways to use when it scores and ranks.

> **Set it once, when you create the collection.** In Chroma you cannot change `space` later. To change it, you create a new collection. With LangChain you pass the same thing: `Chroma(…, collection_configuration={"hnsw": {"space": "cosine"}})`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/measuring-similarity/).
