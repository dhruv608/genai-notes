# Temperature & Max Tokens

> Unit 2 · Build with LangChain · Lesson 4  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/temperature-max-tokens/)

## 1. How Temperature Works

> **Definition.** **Temperature** is a setting that controls how random the model's choice of the next token is. Low temperature gives safe, predictable answers. High temperature gives more creative, surprising ones.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/temperature-max-tokens/).

## 2. One Prompt, Three Temperatures

The same prompt, asked three times at each temperature.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/temperature-max-tokens/).

## 3. Which Temperature to Use

Pick it by the job. Each company allows its own range.

| Your task | Temperature |
|---|---|
| Facts, code, data extraction | 0 to 0.3 |
| Stories, ideas, marketing copy | 0.7 to 1 |

| Company | Range of temperature |
|---|---|
| OpenAI | 0 to 2 |
| Claude | 0 to 1 |
| Gemini | 0 to 2 |
| Mistral | 0 to 1.5 |

> **Temperature 0** is the most consistent setting, but it does not promise the same answer every time. Small differences on the server can still change a word.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/temperature-max-tokens/).

## 4. Max Tokens

> **Definition.** **Max tokens** (`max_tokens`) is the most tokens the model may write in one reply. It controls the cost and keeps answers short.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/temperature-max-tokens/).

## 5. Setting Both in LangChain

Both settings go in the same line that creates the model. Pick your company in each way.

**Gemini**

**Groq**

**Mistral**

**OpenAI**

**Gemini**

**Groq**

**Mistral**

**OpenAI**

