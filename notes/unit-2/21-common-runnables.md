# Common Runnables

> Unit 2 · Build with LangChain · Lesson 14  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/common-runnables/)

## 1. Common Types of Runnables

LangChain has many kinds of runnables. These are the four you will use most. You already used the first one: the pipe makes a `RunnableSequence`.

| Runnable | What it does |
|---|---|
| `RunnableSequence` | Runs steps one after another. You make it with `\|`. |
| `RunnableLambda` | Your own Python function as a step. |
| `RunnablePassthrough` | Gives the input back unchanged. |
| `RunnableParallel` | Gives the same input to many branches at once. The result is a dict. |

> **There are more.** `RunnableBranch` (if / else), `RunnableWithFallbacks` (a backup model) and `RunnableWithMessageHistory` (chat memory) are some. Look at the docs when you need them.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/common-runnables/).

## 2. RunnableLambda: Your Own Function as a Step

Sometimes you need a step the model cannot do: make the text uppercase, count the words. Write it as a plain Python function and put it in the pipe, like any other step.

```mermaid
flowchart LR
  START(["START"]) --> PR["prompt"] --> M["model"] --> PA["parser"] --> F1["make_uppercase<br/>your function"] --> F2["word_counter<br/>your function"] --> END(["END"])
  class START,END term
  class PR,M,PA step
  class F1,F2 fn
classDef term fill:#0e3b3a,stroke:#0e3b3a,color:#ffffff,font-weight:bold
classDef step fill:#d4ecea,stroke:#2a7a79,color:#0e3b3a
classDef fn fill:#fbe5dc,stroke:#c9583a,color:#7a2e1a
classDef mint fill:#e3f5ee,stroke:#4aa58a,color:#14463a
```

## 3. Two Ways to Write It

Put `@chain` above the function, or wrap the function with `RunnableLambda`. Both give you a `RunnableLambda`. Pick a tab.

**@chain**

**RunnableLambda**

## 4. RunnablePassthrough: Give the Input Back

> **Definition.** **RunnablePassthrough** is a step that gives back exactly what it gets.

```mermaid
flowchart LR
  I(["Input<br/>topic: cloud computing"]) --> PT["RunnablePassthrough()"] --> O(["Output<br/>topic: cloud computing"])
  class I,O term
  class PT fn
classDef term fill:#0e3b3a,stroke:#0e3b3a,color:#ffffff,font-weight:bold
classDef step fill:#d4ecea,stroke:#2a7a79,color:#0e3b3a
classDef fn fill:#fbe5dc,stroke:#c9583a,color:#7a2e1a
```

## 5. RunnableParallel: Many Branches at Once

`RunnableParallel` gives the same input to many branches at once and returns a dict. One of the branches can be `RunnablePassthrough`.

```mermaid
flowchart LR
  I(["Input<br/>topic: cloud computing"]) --> S["simple_chain<br/>for a 5-year-old"]
  I --> X["expert_chain<br/>for a senior engineer"]
  S -->|simple_explanation| O(["One dict"])
  X -->|expert_explanation| O
  class I,O term
  class S,X step
classDef term fill:#0e3b3a,stroke:#0e3b3a,color:#ffffff,font-weight:bold
classDef step fill:#d4ecea,stroke:#2a7a79,color:#0e3b3a
classDef fn fill:#fbe5dc,stroke:#c9583a,color:#7a2e1a
classDef mint fill:#e3f5ee,stroke:#4aa58a,color:#14463a
```

```mermaid
flowchart LR
  I(["Input<br/>topic: cloud computing"]) --> S["simple_chain"]
  I --> X["expert_chain"]
  I --> PT["RunnablePassthrough()<br/>input, unchanged"]
  S -->|simple_explanation| O(["One dict"])
  X -->|expert_explanation| O
  PT -->|orignal_topic| O
  class I,O term
  class S,X step
  class PT fn
classDef term fill:#0e3b3a,stroke:#0e3b3a,color:#ffffff,font-weight:bold
classDef step fill:#d4ecea,stroke:#2a7a79,color:#0e3b3a
classDef fn fill:#fbe5dc,stroke:#c9583a,color:#7a2e1a
classDef mint fill:#e3f5ee,stroke:#4aa58a,color:#14463a
```

LangChain docs

[RunnableSequence](https://reference.langchain.com/python/langchain_core/runnables/base/RunnableSequence)

[RunnableLambda](https://reference.langchain.com/python/langchain_core/runnables/base/RunnableLambda)

[RunnableParallel](https://reference.langchain.com/python/langchain_core/runnables/base/RunnableParallel)

[RunnablePassthrough](https://reference.langchain.com/python/langchain_core/runnables/passthrough/RunnablePassthrough)

[All runnables](https://reference.langchain.com/python/langchain-core/runnables)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/common-runnables/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/common-runnables/).
