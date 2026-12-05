# Chat History

> Unit 2 · Build with LangChain · Lesson 9  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/chat-history/)

## 1. An LLM Has No Memory

> **Definition.** An LLM is **stateless**. Every call is new, and the model **does not remember** earlier calls.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chat-history/).

## 2. Memory Is a List You Resend

The model forgets, so **you** keep the memory. Store every message in a list and send the whole list on every call. The reply goes into the list too.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chat-history/).

## 3. What Is a Context Window?

> **Definition.** A **context window** is the **maximum number of tokens** a model can read in **one call**.

The list grows every turn, so one day it no longer fits.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chat-history/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chat-history/).

## 4. MessagesPlaceholder

> **Definition.** A **MessagesPlaceholder** is a slot in a `ChatPromptTemplate` that you **fill with a list of messages**.

A normal blank like `{state}` holds one piece of text. History is a list, so it needs a slot of its own. There are two ways to write it. Pick a tab.

**("placeholder", ...)**

**MessagesPlaceholder(...)**

Now fill the slot with the history.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chat-history/).

The first word of each tuple is a **fixed keyword**, not a name you choose. `"system"`, `"human"` and `"ai"` are the roles from the lesson Writing Messages. `"placeholder"` is one more keyword, and it is not a role. It is the short form of `MessagesPlaceholder`.

LangChain docs

[MessagesPlaceholder](https://reference.langchain.com/python/langchain-core/prompts/chat/MessagesPlaceholder)

[ChatPromptTemplate](https://reference.langchain.com/python/langchain_core/prompts/chat/ChatPromptTemplate)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/chat-history/).
