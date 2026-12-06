<div align="center">

# Generative AI Notes

**Generative AI and Agentic AI. Clear visual lessons with code you can run.**

[**Read the notes on the site →**](https://genai-notes.vercel.app/)

</div>

[![Home page](docs/home.png)](https://genai-notes.vercel.app/)

Notes for **AI engineers** and anyone **learning to become one**. Use them to learn from scratch, to revise before an interview or a project, or to understand a topic better. From your first LLM call to RAG apps and agents that remember, built with LangChain and LangGraph. Every lesson is short, picture-first and comes with the real code.

> **⭐ Star this repo for revision and updates.** New lessons are coming: GraphRAG, advanced agents and more. Starring keeps it in your GitHub list, so you can find it when you need to revise.

## What you will learn

| | Unit | Lessons |
|---|---|---|
| 🚀 | **Start Here: GenAI Basics** | 7 |
| 🔗 | **Build with LangChain** | 18 |
| 📚 | **Chat with Your Data (RAG)** | 11 |
| 🕸️ | **Agents with LangGraph** | 20 |

## Start here

1. Read the lessons on the **[site](https://genai-notes.vercel.app/)**, in order.
2. Open the [`code/`](code/) folder. Each folder matches a few lessons and has its own README.
3. Make your own free API keys (Groq, Gemini, Tavily) and copy `.env.example` to `.env`.

![A lesson page](docs/rag.png)

## Repo layout

```
code/    runnable Python for each topic (README, requirements, .env.example in every folder)
notes/   every lesson as plain markdown, readable here on GitHub
docs/    screenshots
```

The website files (one folder for each lesson, `assets/`, `og/`) sit in the repo root. You can ignore them.

## Code folders

| Folder | Topic | Lessons |
|---|---|---|
| [`02_calling_llm_sdk`](code/02_calling_llm_sdk/) | Calling LLM SDK | [Calling Your First LLM](https://genai-notes.vercel.app/calling-your-first-llm/) |
| [`03_langchain_basics`](code/03_langchain_basics/) | Langchain Basics | [What is LangChain?](https://genai-notes.vercel.app/what-is-langchain/) |
| [`04_prompts`](code/04_prompts/) | Prompts | [What is a Prompt?](https://genai-notes.vercel.app/what-is-a-prompt/) |
| [`05_chat_history`](code/05_chat_history/) | Chat History | [Chat History](https://genai-notes.vercel.app/chat-history/) |
| [`06_structured_output`](code/06_structured_output/) | Structured Output | [Output Parsers](https://genai-notes.vercel.app/output-parsers/) |
| [`07_chains_runnables`](code/07_chains_runnables/) | Chains Runnables | [The Story of Chains](https://genai-notes.vercel.app/the-story-of-chains/), [Common Runnables](https://genai-notes.vercel.app/common-runnables/) |
| [`08_rag_document_loaders`](code/08_rag_document_loaders/) | RAG Document Loaders | [Document Loaders](https://genai-notes.vercel.app/document-loaders/), [Web Loaders](https://genai-notes.vercel.app/web-loaders/) |
| [`09_rag_text_splitting`](code/09_rag_text_splitting/) | RAG Text Splitting | [Text Chunking](https://genai-notes.vercel.app/text-chunking/) |
| [`10_rag_embeddings_vectorstore`](code/10_rag_embeddings_vectorstore/) | RAG Embeddings Vectorstore | [Store and Search](https://genai-notes.vercel.app/store-and-search/), [Build a RAG App](https://genai-notes.vercel.app/build-a-rag-app/) … |
| [`11_tools`](code/11_tools/) | Tools | [Why Tools?](https://genai-notes.vercel.app/why-tools/), [Crypto Price Project](https://genai-notes.vercel.app/crypto-price-project/) |
| [`12_graph_rag`](code/12_graph_rag/) | Graph RAG |  |
| [`13_langgraph_intro_sequential`](code/13_langgraph_intro_sequential/) | Langgraph Intro Sequential | [What Is State?](https://genai-notes.vercel.app/what-is-state/), [The Pipeline Idea](https://genai-notes.vercel.app/the-pipeline-idea/) |
| [`14_langgraph_parallel_reducers`](code/14_langgraph_parallel_reducers/) | Langgraph Parallel Reducers | [Fan-Out and Fan-In](https://genai-notes.vercel.app/fan-out-and-fan-in/) |
| [`15_langgraph_conditional_routing`](code/15_langgraph_conditional_routing/) | Langgraph Conditional Routing | [Conditional RAG](https://genai-notes.vercel.app/conditional-rag/) |
| [`16_langgraph_iterative_loops`](code/16_langgraph_iterative_loops/) | Langgraph Iterative Loops | [Write, Review, Rewrite](https://genai-notes.vercel.app/write-review-rewrite/) |
| [`17_langgraph_memory_human_in_loop`](code/17_langgraph_memory_human_in_loop/) | Langgraph Memory Human In Loop | [Memory](https://genai-notes.vercel.app/memory/), [Human-in-the-Loop](https://genai-notes.vercel.app/human-in-the-loop/) … |
| [`18_langgraph_routing`](code/18_langgraph_routing/) | Langgraph Routing | [Routing](https://genai-notes.vercel.app/routing/) |
| [`19_langgraph_orchestrator_worker`](code/19_langgraph_orchestrator_worker/) | Langgraph Orchestrator Worker | [Orchestrator-Worker](https://genai-notes.vercel.app/orchestrator-worker/) |
| [`20_langgraph_agent_streaming`](code/20_langgraph_agent_streaming/) | Langgraph Agent Streaming | [Agents](https://genai-notes.vercel.app/agents/), [Streaming](https://genai-notes.vercel.app/streaming/) |

## Syllabus

### Unit 1: Start Here: GenAI Basics

- [What is GenAI?](https://genai-notes.vercel.app/what-is-genai/) – Definition, Google vs ChatGPT, traditional AI vs GenAI
- [GenAI in Action](https://genai-notes.vercel.app/genai-in-action/) – What GenAI creates and what AI engineers build
- [What is an LLM?](https://genai-notes.vercel.app/what-is-an-llm/) – How an LLM predicts, parameters and tokens
- [Prompt to Response](https://genai-notes.vercel.app/prompt-to-response/) – Prompt to response, apps vs code, and how the API works
- [Virtual Environment & uv](https://genai-notes.vercel.app/virtual-environment-uv/) – What a virtual environment is, pip and uv, installing uv, requirements.txt, and the three setup commands
- [API Keys and Limits](https://genai-notes.vercel.app/api-keys-and-limits/) – What an API key is, the .env file, the default key names, free plan limits, and the three common key errors
- [Calling Your First LLM](https://genai-notes.vercel.app/calling-your-first-llm/) – Package and API key for each company, then call Gemini, Groq and Mistral

### Unit 2: Build with LangChain

- [What's the Issue?](https://genai-notes.vercel.app/whats-the-issue/) – Switch company and every line changes. We need something better
- [What is LangChain?](https://genai-notes.vercel.app/what-is-langchain/) – What LangChain is, and the toolbox of building blocks it gives you
- [Your First LangChain Call](https://genai-notes.vercel.app/your-first-langchain-call/) – Install a package, then create the model with a class or init_chat_model
- [Temperature & Max Tokens](https://genai-notes.vercel.app/temperature-max-tokens/) – How random the answer is, and how long it can be
- [What is a Prompt?](https://genai-notes.vercel.app/what-is-a-prompt/) – What a prompt is, the three message types and the system prompt
- [Writing Messages](https://genai-notes.vercel.app/writing-messages/) – The four roles, three ways to write messages, personalities and role mistakes
- [Prompt Templates](https://genai-notes.vercel.app/prompt-templates/) – The f-string problem, prompt templates, and templates with many blanks
- [Your First Chatbot](https://genai-notes.vercel.app/your-first-chatbot/) – What a chatbot is, the loop, a first chatbot in a few lines, and what each line does
- [Chat History](https://genai-notes.vercel.app/chat-history/) – Why LLMs forget, resending the history, the context window and MessagesPlaceholder
- [Output Parsers](https://genai-notes.vercel.app/output-parsers/) – What output parsers are and the string, list, JSON and Pydantic parsers
- [Structured Output](https://genai-notes.vercel.app/structured-output/) – Structured output with a Pydantic schema: PydanticOutputParser and with_structured_output
- [The Story of Chains](https://genai-notes.vercel.app/the-story-of-chains/) – Old chains, the 3 repeated steps, deprecation
- [Pipe & Runnables](https://genai-notes.vercel.app/pipe-runnables/) – The pipe operator and the Runnable standard
- [Common Runnables](https://genai-notes.vercel.app/common-runnables/) – The common runnables: your own function as a step (RunnableLambda), RunnableParallel and RunnablePassthrough, and a pointer to more
- [Why Tools?](https://genai-notes.vercel.app/why-tools/) – Why LLMs cannot know live data, and how a tool lets them ask for it
- [Tool Calling in Code](https://genai-notes.vercel.app/tool-calling-in-code/) – Make a tool with @tool, attach tools with bind_tools, the five-step tool-calling flow, and Tavily web search
- [Crypto Price Project](https://genai-notes.vercel.app/crypto-price-project/) – A small project: a tool that calls a free price API for any coin, and a model that uses it
- [Web Search with Tavily](https://genai-notes.vercel.app/web-search-with-tavily/)

### Unit 3: Chat with Your Data (RAG)

- [What is RAG?](https://genai-notes.vercel.app/what-is-rag/) – Why LLMs need your data, what RAG is, and the whole pipeline in one picture
- [What Is an Embedding Vector?](https://genai-notes.vercel.app/what-is-an-embedding-vector/) – What an embedding vector is, a movie example, why we need it, and which models make it
- [From Chunk to Vector](https://genai-notes.vercel.app/from-chunk-to-vector/) – A chunk to a vector: the ready-made model, its table, attention, average and normalize
- [Store and Search](https://genai-notes.vercel.app/store-and-search/) – What a vector database stores, the two jobs (store and search), how one question is searched, and top-k
- [Measuring Similarity](https://genai-notes.vercel.app/measuring-similarity/) – Cosine similarity, dot product and Euclidean distance with tables, and where you set the choice in Chroma, Pinecone and Qdrant
- [Fast Search (ANN)](https://genai-notes.vercel.app/fast-search-ann/) – Why brute force is slow, what ANN is, its five families, and IVF, HNSW and PQ explained
- [Document Loaders](https://genai-notes.vercel.app/document-loaders/) – What a Document is and how to use it, what a loader is, the types of loaders, and how PyPDFLoader works
- [Web Loaders](https://genai-notes.vercel.app/web-loaders/) – BeautifulSoup, WebBaseLoader, RecursiveUrlLoader and PlaywrightURLLoader: what each does, the headless browser, and what to install
- [Text Chunking](https://genai-notes.vercel.app/text-chunking/) – What chunking is and why, chunk_size and chunk_overlap, the four kinds of text splitters, the recursive splitter, split_text and split_documents
- [Build a RAG App](https://genai-notes.vercel.app/build-a-rag-app/) – The two parts of a RAG app, load and split, embed and store, first and next run, retrieve, augment and generate, and other models and stores
- [Free RAG with Hugging Face](https://genai-notes.vercel.app/free-rag-with-hugging-face/) – Multi-turn chat that retrieves

### Unit 4: Agents with LangGraph

- [Why LangGraph?](https://genai-notes.vercel.app/why-langgraph/) – Why a chain is not enough, the four levels of AI apps, and what state, node and edge mean
- [Shapes and Powers](https://genai-notes.vercel.app/shapes-and-powers/) – The six workflows we build in this unit, and which job needs which shape
- [Chains vs Graphs](https://genai-notes.vercel.app/chains-vs-graphs/) – Linear chains vs cyclic graphs
- [What Is State?](https://genai-notes.vercel.app/what-is-state/) – Why steps share data, what the state is, and why a node returns only what it changes
- [State Types & Reducers](https://genai-notes.vercel.app/state-types-reducers/) – The four ways to write the state, and reducers: overwrite or merge
- [Building a Graph](https://genai-notes.vercel.app/building-a-graph/) – Why we describe the flow, then add_node, add_edge with START and END, and compile and invoke
- [Conditional Edges](https://genai-notes.vercel.app/conditional-edges/) – Conditional edges: a router function that picks the next node, for a loop and for many paths
- [The Pipeline Idea](https://genai-notes.vercel.app/the-pipeline-idea/) – Why one big prompt fails, the assembly-line idea, and the three nodes with their roles
- [Build and Run](https://genai-notes.vercel.app/build-and-run/) – The full graph, running it, an example result, and why a pipeline beats one prompt
- [Fan-Out and Fan-In](https://genai-notes.vercel.app/fan-out-and-fan-in/) – Why run independent checks together, fan-out and fan-in, and the three checks
- [Merging with Reducers](https://genai-notes.vercel.app/merging-with-reducers/) – Three nodes writing one key, the merge reducer, running it, and other reducers
- [Routing](https://genai-notes.vercel.app/routing/) – Why one prompt cannot serve every question, the router node, conditional edges, and three real routes
- [Orchestrator-Worker](https://genai-notes.vercel.app/orchestrator-worker/) – Planning parts at run time, Send for one worker each, the add reducer, and parallel versus orchestrator-worker
- [Write, Review, Rewrite](https://genai-notes.vercel.app/write-review-rewrite/) – Why one try is not enough, reflection, the writer and reviewer nodes, and the stop rule
- [Run It, Then Add Tools](https://genai-notes.vercel.app/run-it-then-add-tools/) – Running the loop, adding a search tool, and two loops in one graph
- [Agents](https://genai-notes.vercel.app/agents/) – Tools as functions, the model loop, tools_condition, a real five step run, and agent versus workflow
- [Streaming](https://genai-notes.vercel.app/streaming/) – Why stream, the updates mode, the messages mode, and reading the chunks
- [Memory](https://genai-notes.vercel.app/memory/) – Persisting state across turns
- [Human-in-the-Loop](https://genai-notes.vercel.app/human-in-the-loop/) – Pausing for human approval
- [Conditional RAG](https://genai-notes.vercel.app/conditional-rag/) – Adaptive routing between RAG paths

## Keys and safety

Your own keys go in a local `.env` file. It is never committed, and `.env.example` shows only the names.

## Author

Made by **Dhruv Narang** · [LinkedIn](https://www.linkedin.com/in/dhruvnarang608) · [GitHub](https://github.com/dhruv608). Questions or fixes are welcome as issues.

## License

[MIT](LICENSE). Free to use and share. Please keep the credit.
