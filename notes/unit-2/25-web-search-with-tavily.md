# Web Search with Tavily

> Unit 2 · Build with LangChain · Lesson 18  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/web-search-with-tavily/)

## 1. A Ready-Made Tool: Web Search

Tavily is a ready-made web search tool. The model asks for a search, we run it, and the results go back into a slot in the prompt.

```mermaid
flowchart LR
  Q(["Question"]) --> M1["Model<br/>asks for a search"] --> T["We run<br/>Tavily"] --> S["Results go in the<br/>tool_messages slot"] --> M2["Model writes<br/>the answer"] --> A(["Final answer"])
  class Q,A term
  class M1,M2 step
  class T fn
  class S slot
classDef term fill:#0e3b3a,stroke:#0e3b3a,color:#ffffff,font-weight:bold
classDef step fill:#d4ecea,stroke:#2a7a79,color:#0e3b3a
classDef fn fill:#fbe5dc,stroke:#c9583a,color:#7a2e1a
classDef slot fill:#e3f5ee,stroke:#4aa58a,color:#14463a
```

LangChain docs

[@tool](https://reference.langchain.com/python/langchain_core/tools/convert/tool)

[ToolMessage](https://reference.langchain.com/python/langchain_core/messages/tool/ToolMessage)

[TavilySearch](https://docs.langchain.com/oss/python/integrations/tools/tavily_search)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/web-search-with-tavily/).
