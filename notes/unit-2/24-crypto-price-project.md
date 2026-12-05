# Crypto Price Project

> Unit 2 · Build with LangChain · Lesson 17  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/crypto-price-project/)

## What We Build

Ask a model for the price of any coin: Bitcoin, Ethereum, Dogecoin. It cannot know it, because prices change every minute. So we give it a tool that asks a free price API.

```mermaid
flowchart LR
  Q(["Question"]) --> M1["Model<br/>asks for the tool"] --> T["Our function<br/>calls the API"] --> A["The price<br/>comes back"] --> M2["Model<br/>writes the answer"] --> R(["Final answer"])
  class Q,R term
  class M1,M2 step
  class T fn
  class A api
classDef term fill:#0e3b3a,stroke:#0e3b3a,color:#ffffff,font-weight:bold
classDef step fill:#d4ecea,stroke:#2a7a79,color:#0e3b3a
classDef fn fill:#fbe5dc,stroke:#c9583a,color:#7a2e1a
classDef api fill:#e3f5ee,stroke:#4aa58a,color:#14463a
```

## The Price API

An API is a web link that gives you data. Coinbase gives the live price of a coin at a link. You can open it in a browser.

| Part | What it means |
|---|---|
| `api.coinbase.com/v2/prices` | the price service of Coinbase |
| **SYMBOL** | the coin: `BTC`, `ETH`, `DOGE` |
| **CURRENCY** | the money: `USD` (dollars) or `INR` (rupees) |
| `spot` | the price right now |

| Test | Open this link |
|---|---|
| **1. Bitcoin in dollars** | [`https://api.coinbase.com/v2/prices/BTC-USD/spot`](https://api.coinbase.com/v2/prices/BTC-USD/spot) |
| **2. Ethereum in rupees** | [`https://api.coinbase.com/v2/prices/ETH-INR/spot`](https://api.coinbase.com/v2/prices/ETH-INR/spot) |

```text
{"data": {"amount": "59626.785", "base": "BTC", "currency": "USD"}}
```

> **The link.** This is the whole address. Only two parts change: the **coin** and the **currency**.

> **Try it now.** Click a link. It opens in the browser, and you see the live price.

> **You see.** A small answer, like this one for Bitcoin.

> **Change the link.** Type `DOGE-USD` or `SOL-INR` in place of the words and press Enter. Another coin, another price.

> **Read the price.** The price is inside `["data"]["amount"]`.

> **No key needed.** This API is free and open. You do not need an account.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/crypto-price-project/).

## The Tool

The tool is a normal function with `@tool` above it. It calls the API and gives back the price.

```text
@tool
def get_crypto_price(symbol: str, currency: str) -> str:
    """Get the current price of one coin. symbol is the coin symbol, like BTC, ETH or DOGE. currency is USD or INR."""
    url = f"https://api.coinbase.com/v2/prices/{symbol}-{currency}/spot"
    response = requests.get(url)
    data = response.json()
    return data["data"]["amount"]
```

> **The docstring.** It tells the model what the tool does, and what to send.

> **Two arguments.** `symbol` is the coin, like `ETH`. `currency` is `USD` or `INR`. The model chooses them from your question.

> **You say the name, the tool needs the symbol.** You ask for Ethereum. The model sends `ETH` by itself. That is why the docstring gives examples: `BTC, ETH or DOGE`. The model knows most symbols from its training, like `DOT` or `SHIB`. If it sends a symbol the API does not know, the API gives an error.

> **The answer of the API.** `requests.get(url)` calls the link. `response.json()` turns the answer into a dictionary, and we keep it in `data`. `data["data"]["amount"]` is the price.

> **The return.** The tool gives back only the price, as text. The model writes the sentence.

> **The package.** `requests` makes the call to the API. Install it with `pip install requests`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/crypto-price-project/).

## Run It

We give the tool to the model, ask a question, and run the tool the model asks for.

| You ask | The model asks for | The model answers |
|---|---|---|
| What is the price of Ethereum in rupees right now? | `get_crypto_price` with `ETH` and `INR` | about ₹169,814 per ETH |
| What is the price of Dogecoin in dollars? | `get_crypto_price` with `DOGE` and `USD` | about $0.059 per coin |
| Tell me a short joke. | no tool | a joke, straight from the model |

```text
llm = init_chat_model("groq:openai/gpt-oss-20b")
llm_with_tools = llm.bind_tools(tools)
```

> **Give the tool to the model.** Same as before: `bind_tools`.

> **Ask, run, answer.** The model asks for the tool. We run it. We send the result back, and the model answers. The whole file is in the Code tab.

> **Try your own coin.** Ask for Solana, Cardano or Litecoin. The same tool works for every coin on the API. We did not write a tool for each coin.

> **Run it twice.** The price is a little different each time. The model did not know it before. The tool brought it, live.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/crypto-price-project/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/crypto-price-project/).
