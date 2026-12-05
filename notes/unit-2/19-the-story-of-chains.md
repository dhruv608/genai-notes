# The Story of Chains

> Unit 2 · Build with LangChain · Lesson 12  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/the-story-of-chains/)

## 1. The Same 3 Steps Every Time

Every app we built repeats the same three steps by hand.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/the-story-of-chains/).

## 2. LLMChain: One Prompt, One Model

LangChain's first answer (2022) was to join the steps into one object called a **chain**. An `LLMChain` joins one prompt and one model. You give it the blank, and it gives back the answer as text.

| You give | You get |
|---|---|
| AI model | Neural Nexus Labs |
| Electric Skateboard | Volt Glide |

```text
from langchain_classic.chains.llm import LLMChain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model

model = init_chat_model(model="mistralai:open-mistral-nemo")

prompt1 = ChatPromptTemplate.from_template(
    "What is a catchy company name for a business that makes {product}? Give ONLY the name in 2-3 words."
)
chain1 = LLMChain(llm=model, prompt=prompt1)

result = chain1.invoke({"product": "AI model"})
print(result["text"])
```

> **Two examples.** Change the product, run again. Nothing else changes.

> **Why use it?** The prompt and the model run together, in one call. You do not fill the prompt, call the model and read the reply by hand.

> **Why plain text?** An LLMChain has a `StrOutputParser` inside. It takes the text out of the model's reply and gives it back under the key `'text'`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/the-story-of-chains/).

## 3. SimpleSequentialChain: Chain 1 Into Chain 2

A `SimpleSequentialChain` runs chains one after another. The answer of chain 1 goes into chain 2.

| You give | You get |
|---|---|
| Electric Skateboard | Volt Glide: Power Up, Glide On. |
| AI model | QuantumSynth AI: Amplify Your Ideas with Quantum Precision. |

```text
from langchain_classic.chains.sequential import SimpleSequentialChain

prompt2 = ChatPromptTemplate.from_template(
    "Write a punchy 1-line advertising slogan for a company named {company_name}."
)
chain2 = LLMChain(llm=model, prompt=prompt2)

overall_legacy_chain = SimpleSequentialChain(
    chains=[chain1, chain2]
)

final_slogan = overall_legacy_chain.run("Electric Skateboard")
print(final_slogan)
```

> **Two examples.** Chain 1 writes a company name. Chain 2 writes a slogan for that name.

> **Why use it?** Use it when the answer of one step is the input of the next step. Here the name from chain 1 fills the blank `{company_name}` in chain 2.

> **What comes back?** Only the last answer. The company name in the middle is not shown.

> **`.run`** shows a deprecation warning. It still works.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/the-story-of-chains/).

## 4. What's the Issue, Then?

Old chains worked, but they had real problems.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/the-story-of-chains/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/the-story-of-chains/).
