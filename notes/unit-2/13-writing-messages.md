# Writing Messages

> Unit 2 · Build with LangChain · Lesson 6  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/writing-messages/)

## 1. The Four Roles

Every message has a role, because the provider's API must know who is speaking. LangChain writes a role in two ways: a short **tuple** like `("system", "...")`, or a **message class** like `SystemMessage`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/writing-messages/).

## 2. Three Ways to Send a Prompt

In LangChain you send a prompt with `model.invoke()`. You can pass a plain string, a list of tuples, or a list of message classes. Same idea, three ways to write it.

**String**

**Tuples**

**Message classes**

## 3. Same Question, New Personality

The question stays the same. Only the system prompt changes, and the model changes how it talks. Pick a personality.

**One word**

**Friendly teacher**

**Amitabh Bachchan style**

**Samay Raina style**

## 4. Common Role Mistakes

A wrong role fails inside LangChain, before anything is sent to the model. LangChain tells you which role it did not understand.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/writing-messages/).
