# From Chunk to Vector

> Unit 3 · Chat with Your Data (RAG) · Lesson 3  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/from-chunk-to-vector/)

## 1. The Goal

We have a chunk of text, "the river bank". We want one vector for it. Who turns the chunk into a vector?

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/from-chunk-to-vector/).

## 2. Inside the Embedding Model: Four Steps

The embedding model is already made by a company. We are not building it. We only look inside to see how it works. It does four steps, one after another.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/from-chunk-to-vector/).

## 3. Step 1: The Tokenizer Cuts the Text

The first step cuts the chunk into small pieces, and gives each piece an ID.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/from-chunk-to-vector/).

## 4. Step 2: The Embedding Table Gives the Rows

The second step looks up one row of numbers for each ID in the **embedding table**.

|  | col 1 | col 2 | col 3 |
|---|---|---|---|
| the | 0.50 | 0.40 | 1.60 |
| river | 2.80 | 0.40 | 0.50 |
| bank | 1.60 | 1.40 | 0.30 |

> **The ID is the row number in the embedding table.** We copy the row. The embedding table never changes while we use it. Its numbers were learned when the model was trained. But the row for "bank" is the same in every sentence, so it does not yet know if this is a river bank or a money bank.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/from-chunk-to-vector/).

## 5. Step 3: Attention Uses the Context

Our rows are generic. Attention changes them using the other words in the sentence.

|  | col 1 | col 2 | col 3 |
|---|---|---|---|
| the | 0.50 | 0.40 | 1.60 |
| river | 2.80 | 0.40 | 0.50 |
| bank | 1.60 | 1.40 | 0.30 |

| "bank" with | Multiply the matching numbers, and add | Score |
|---|---|---|
| the | 1.6×0.5 + 1.4×0.4 + 0.3×1.6 | **1.84** |
| river | 1.6×2.8 + 1.4×0.4 + 0.3×0.5 | **5.19** |
| bank | 1.6×1.6 + 1.4×1.4 + 0.3×0.3 | **4.61** |

| Word | Score | e to the power of the score | Share = that number ÷ 286.2 |
|---|---|---|---|
| the | 1.84 | 6.3 | **0.022** (2.2%) |
| river | 5.19 | 179.5 | **0.627** (62.7%) |
| bank | 4.61 | 100.5 | **0.351** (35.1%) |
| **Total** |  | **286.2** | **1.000 (100%)** |

| Word | Share | Its row | Share × its row |
|---|---|---|---|
| the | 0.022 | [0.5, 0.4, 1.6] | [0.011, 0.009, 0.035] |
| river | 0.627 | [2.8, 0.4, 0.5] | [1.756, 0.251, 0.313] |
| bank | 0.351 | [1.6, 1.4, 0.3] | [0.562, 0.491, 0.105] |
| **Add them up** |  |  | **[2.328, 0.751, 0.454]** |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/from-chunk-to-vector/).

## 6. Step 4: Average and Normalize

The last step turns many rows into one vector.

|  | col 1 | col 2 | col 3 |
|---|---|---|---|
| the | 1.360 | 0.573 | 1.055 |
| river | 2.740 | 0.445 | 0.494 |
| bank | 2.328 | 0.751 | 0.454 |
| **Add the three rows** | 6.428 | 1.769 | 2.003 |
| **Divide by 3 (the average)** | **2.143** | **0.590** | **0.668** |

| What we do | col 1 | col 2 | col 3 | All three |
|---|---|---|---|---|
| The average row | 2.143 | 0.590 | 0.668 |  |
| Square each number | 4.592 | 0.348 | 0.446 | add them: **5.385** |
| Square root of that sum = the magnitude |  |  |  | **2.321** |
| **Divide each number by 2.321 = the embedding** | **0.923** | **0.254** | **0.288** |  |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/from-chunk-to-vector/).

## 7. Does the Length Carry Meaning?

We divided by the magnitude and kept only the direction. Is the length really worth nothing?

|  | A model trained on direction (most text embedding models) | A model trained for the dot product (a few models) |
|---|---|---|
| What the length means | Nothing useful. It can come from things like the length of the text, or how the words were averaged. | It can carry a signal, such as how important or popular something is. |
| Are [3, 4] and [6, 8] the same? | Yes, the same meaning. | No. The longer one can score higher for every question. |
| What we do | Normalize. Compare by direction (cosine). | Do not normalize. Use the metric the docs say, the dot product. |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/from-chunk-to-vector/).

## 8. In Code

One call does all four steps for you. Which model you call depends on your app.

**Mistral**

**OpenAI**

**Gemini**

**Open source**

LangChain docs

[Embeddings](https://reference.langchain.com/python/langchain_core/embeddings/embeddings/Embeddings)

[OpenAIEmbeddings](https://reference.langchain.com/python/langchain-openai/embeddings/base/OpenAIEmbeddings)

[GoogleGenerativeAIEmbeddings](https://reference.langchain.com/python/langchain-google-genai/embeddings/GoogleGenerativeAIEmbeddings)
