# Pipe & Runnables

> Unit 2 · Build with LangChain · Lesson 13  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/pipe-runnables/)

## 1. The Pipe: One Line Instead of Three

LangChain's fix: stop making a class for every job. Join any steps with one symbol.

> **Definition.** The **pipe** `|` takes the output of the left side and gives it to the right side. This way of joining steps is called **LCEL**, the **LangChain Expression Language**.

| Part | What it does |
|---|---|
| `prompt` | Fills the blank `{state}` and makes the question. |
| `model` | Reads the question and writes the answer. |
| `parser` | Takes the text out of the model's reply. |

```text
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser

model = init_chat_model(model="mistralai:open-mistral-nemo")

prompt = ChatPromptTemplate.from_template("What is the capital of {state}? Answer in one short sentence.")

parser = StrOutputParser()
```

```text
chain = prompt | model | parser
```

```text
res = chain.invoke({"state":"Gujarat"})
print(res)
```

> **Step 1. The three parts.** Every question goes through the same three steps. Each step is an object.

> **Step 2. Join them with the pipe.** The answer of the left side goes into the right side. Three steps become one object, `chain`.

> **Step 3. Run it.** One `invoke` runs all three steps. The input is a dictionary. The key is the blank of the prompt.

> **Why use the pipe?** Without it you call the prompt, then the model, then the parser, and pass the result along by hand. With the pipe you write the steps once and call the chain.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/pipe-runnables/).

## 2. What Is a Runnable?

> **Definition.** A **Runnable** is anything in LangChain you can run with `.invoke()`.

The name says it: **Run + able** = something you are able to run. The prompt, the model, the parser and the chain are all runnables, so all of them have the same methods.

| These are all runnables | So each one has |
|---|---|
| Prompt, model, parser | `invoke`, `stream`, `batch` |
| A chain made with the pipe | the same three methods |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/pipe-runnables/).

Run the chain from the last section in three ways. Pick a tab.

**invoke**

**stream**

**batch**

## 3. A Chain Is a Runnable Too

Because a chain is a runnable, you can use it inside another chain.

| You give | You get |
|---|---|
| cool lightweight laptop | Nimbus Gear: Elevate Every Ride. |
| Electric Cycle | Volt Glide: Charge Ahead, Glide Forward. |

```text
prompt1 = ChatPromptTemplate.from_template(
    "What is a catchy company name for a business that makes {product}? Give ONLY the name in 2-3 words."
)
chain1  = prompt1 | model | parser

prompt2 = ChatPromptTemplate.from_template(
    "Write a punchy 1-line advertising slogan for a company named {company_name}."
)
chain2 = prompt2 | model | parser
```

```text
chain = ({'company_name':chain1} | chain2)
```

```text
slogan = chain.invoke({"product":"cool lightweight laptop"})
print(slogan)
```

> **Step 1. Two chains.** Same `model` and `parser` as before. `chain1` writes a company name. `chain2` writes a slogan for a company name.

> **Step 2. Join the two chains.** `chain1` is a runnable, so it can sit inside the chain. The dictionary saves its answer under the key `company_name`. That fills the blank `{company_name}` in `prompt2`.

> **Step 3. Run it.** Give only the first input. `chain1` runs first, then `chain2`.

> **Why use it?** The answer of one chain is the input of the next one, and you run both with one `invoke`. It is the same job as `SimpleSequentialChain`, with the pipe.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/pipe-runnables/).

LangChain docs

[Runnable](https://reference.langchain.com/python/langchain_core/runnables/base/Runnable)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/pipe-runnables/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/pipe-runnables/).
