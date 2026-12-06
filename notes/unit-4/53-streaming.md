# Streaming

> Unit 4 · Agents with LangGraph · Lesson 17  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/streaming/)

## The Problem: Waiting in Silence

`invoke` gives us the answer only at the end. A graph with tools and loops can take many seconds.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/streaming/).

## Two Modes

We choose what to stream with `stream_mode`.

| Mode | What we get | Use it for |
|---|---|---|
| `"updates"` | one chunk each time a node finishes | showing steps and progress |
| `"messages"` | the model's answer, token by token | a chat that types like ChatGPT |

> **`app.stream(…)` replaces `app.invoke(…)`.** It gives a loop of chunks instead of one final result.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/streaming/).

## Updates: One Chunk for Each Node

We print what each node returned, as soon as it finishes.

| What we printed | Node | Meaning |
|---|---|---|
| `[llm_call] ai: '' tool_calls=1` | llm_call | the model asked for one tool and wrote no text yet |
| `[tools] tool: '8.89' tool_calls=0` | tools | the tool ran and returned 8.89 |
| `[llm_call] ai: 'Your CGPA is 8.89 …' tool_calls=0` | llm_call | the final answer, with no more tool calls |

```text
for chunk in app.stream({"messages": [("user", question)]}, stream_mode="updates"):
    for node_name, update in chunk.items():
        last = update["messages"][-1]
        print(f"[{node_name}] {last.type}: {str(last.content)[:80]!r} tool_calls={len(getattr(last, 'tool_calls', []))}")
```

> **These three lines came from a real run.** They are the agent loop from the last lesson, seen one step at a time.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/streaming/).

## Messages: Token by Token

We print the model's answer while it is being written.

| Part | What it does |
|---|---|
| `stream_mode="messages"` | gives `(token, metadata)`: a piece of text and where it came from |
| `metadata["langgraph_node"]` | the name of the node that made the token. We keep only `llm_call` |
| `end="", flush=True` | prints without a new line, so the words appear one after another |

```text
for token, metadata in app.stream({"messages": [("user", question)]}, stream_mode="messages"):
    if metadata["langgraph_node"] == "llm_call" and token.content:
        print(token.content, end="", flush=True)
print()
```

> **Result of the real run:** `Your CGPA is **8.89**.` It arrived in small pieces, not in one go.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/streaming/).

LangGraph docs

[Streaming](https://docs.langchain.com/oss/python/langgraph/streaming)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/streaming/).
