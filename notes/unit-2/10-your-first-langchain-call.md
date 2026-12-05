# Your First LangChain Call

> Unit 2 · Build with LangChain · Lesson 3  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/your-first-langchain-call/)

## 1. Two Ways to Call a Model

Remember "What's the Issue?" This is the fix. Pick your company in each way and you get the full code. The last three lines are the same in both.

**Gemini**

**Groq**

**Mistral**

**OpenAI**

**Gemini**

**Groq**

**Mistral**

**OpenAI**

## 2. What Comes Back

When you call **model.invoke()**, LangChain gives back one standard object called an **AIMessage**. The object is the same for every company. What is inside `content` can be different.

| Model | What response.content is | Get the text |
|---|---|---|
| `gemini-2.5-flash` | A string: `'The capital of India is **New Delhi**.'` | `response.content` or `response.text` |
| `gemini-3.5-flash` | A list of blocks: `[{'type': 'text', 'text': 'The capital of India is **New Delhi**.', 'extras': {...}}]` | `response.text` |

> **response** is the whole AIMessage.

> **response.text** gives only the text, whatever the shape of `content` is.

> **extras** holds a signature, an encoded note about the model's thinking. You can ignore it.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/your-first-langchain-call/).

## 3. Which Way Should You Use?

- **Way 1:** use it when you need settings that only one company has.
- **Way 2:** use it when you want to switch companies easily. This is our default in the course.

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/your-first-langchain-call/).
