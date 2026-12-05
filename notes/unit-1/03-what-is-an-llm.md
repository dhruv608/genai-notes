# What is an LLM?

> Unit 1 · Start Here: GenAI Basics · Lesson 3  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/what-is-an-llm/)

## 1. What Is a Large Language Model (LLM)?

> **Definition.** A **Large Language Model** is an AI model trained on huge amounts of text that can understand and generate human language. It is the engine behind ChatGPT, Claude and Gemini.

- **L**arge: billions of parameters, trained on a huge amount of text
- **L**anguage: reads and writes human language
- **M**odel: a program that learned from data, not from written rules

**Fun fact:** Training GPT-4 cost OpenAI more than $100 million (₹800+ crore), as CEO Sam Altman said in 2023.

## 2. How an LLM Thinks **Predicts**

Prompt: *"The capital of India is ..."* goes into the **LLM** (a Transformer neural network), which gives a probability for every token in its vocabulary.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-an-llm/).

## 3. What Are Parameters?

> **Definition.** **Parameters** are the **weights and biases** inside a model. They are numbers the model learns during training, and together they store everything it knows. "8B" means 8 billion of them.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-an-llm/).

**Bigger is smarter:** more parameters usually means a more capable model.

## 4. What Is a Token?

> **Definition.** A **token** is the small piece of text an LLM reads and writes. It can be a whole word, part of a word, or a symbol. The model never sees letters or words, only the **number (ID)** of each token.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/what-is-an-llm/).

**Why do we need tokens?** Computers only work with numbers, so text has to become numbers first. Letters would make every text very long. Whole words would need a huge vocabulary and would break on new words. Tokens are the middle way. Cost, speed and the context window are all counted in tokens.

**Rule of thumb:** 1 \text{ token} \approx 0.75 \text{ words} (about 4 characters in English). Try it yourself at [platform.openai.com/tokenizer](https://platform.openai.com/tokenizer).

**Every company has its own tokenizer** (its own algorithm and vocabulary), so the same text can become different tokens and IDs in different models.

**Recap: what happens after the ID?** Each ID is looked up in a table and becomes a list of numbers (an embedding). The Transformer works on these numbers and gives a score to every token in the vocabulary. The scores become the probabilities you saw above, and the model picks the next token.

**Vocabulary size** is the number of different tokens a model knows. GPT-2 had about 50k (50,257). Llama 3 has about 128k, and newer models go higher.

**What about other languages?** The vocabulary is shared by all languages, so there is no separate English vocabulary. Languages like Hindi get fewer whole-word tokens, so the same sentence breaks into more pieces. That costs more tokens and fills the context window faster.
