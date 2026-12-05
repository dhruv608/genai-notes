# What's the Issue?

> Unit 2 · Build with LangChain · Lesson 1  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/whats-the-issue/)

## 1. Day 1: Your App Works

You build your app with Gemini. A few lines, and it works.

```text
from google import genai
client = genai.Client(api_key=...)
response = client.models.generate_content(model=..., contents=...)
print(response.text)
```

## 2. Day 30: "Switch to Groq"

It sounds like a small change. Look at what happens to the same lines:

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/whats-the-issue/).

## 3. Day 60: "Now Try Mistral"

A month later, someone finds a model that is better for Hindi. So you do it again.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/whats-the-issue/).

Every move is a rewrite.

## 4. Now Imagine 50 Files

Your app does not call the model once. It calls it in many places.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/whats-the-issue/).

Each one needs a new package, a new call and a new way to read the answer. Tests break. Small bugs appear in places you forgot about. And this happens every time you switch.

## 5. What We Need

We do not want to rewrite our code for every company. We want **one way to call any model**, where switching means changing only the name.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/whats-the-issue/).

## 6. Then Someone Built This

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/whats-the-issue/).

That is **LangChain**. Next: what it is and how it works.
