# Output Parsers

> Unit 2 · Build with LangChain · Lesson 10  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/output-parsers/)

## 1. Why Structured Output?

Apps send data through an API, save it in a database, or show it on a screen. All of them need **data**. But an LLM always answers in **text**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/output-parsers/).

## 2. What Is an Output Parser?

> **Definition.** An **output parser** **converts the model's reply text** into the **structure** your app needs.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/output-parsers/).

## 3. Types of Output Parsers

LangChain gives you ready-made parsers. Some of them also give you **format instructions**: text you add to your prompt, so the model writes in the right shape. You get it by calling `get_format_instructions()` on the parser.

**StrOutputParser**

**CommaSeparatedListOutputParser**

**JsonOutputParser**

LangChain docs

[StrOutputParser](https://reference.langchain.com/python/langchain_core/output_parsers/string/StrOutputParser)

[CommaSeparatedListOutputParser](https://reference.langchain.com/python/langchain_core/output_parsers/list/CommaSeparatedListOutputParser)

[JsonOutputParser](https://reference.langchain.com/python/langchain_core/output_parsers/json/JsonOutputParser)

[PydanticOutputParser](https://reference.langchain.com/python/langchain_core/output_parsers/pydantic/PydanticOutputParser)

## 4. What the Parser Does With the Reply

A parser does not clean the reply by magic. Each parser reads the text in its own way, and a model sometimes writes more than you asked.

> **The format instructions do not ask for backticks.** Many chat models write JSON inside a ````json` block by habit. The JSON parser is built for this.

> **The comma parser only splits at commas.** Extra sentences or backticks stay in the list.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/output-parsers/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/output-parsers/).
