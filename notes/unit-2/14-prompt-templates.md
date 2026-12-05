# Prompt Templates

> Unit 2 · Build with LangChain · Lesson 7  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/prompt-templates/)

## 1. Your Prompt Works

You are building a state capital app. You write the question with an f-string, and it works.

```text
state = "Punjab"
response = model.invoke(f"What is the capital of {state}?")
print(response.content)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/prompt-templates/).

## 2. Then Your Prompts Multiply

The app grows. The same prompt, with the same rules, is now copied into many files. Then the rules change.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/prompt-templates/).

## 3. The Fix: A Prompt Template

> **Definition.** A **prompt template** is a **prompt written once**, with **blanks (placeholders)** that you fill in later.

Like a blank form, you print it once and fill it in for every person. In LangChain you fill the blanks with `.invoke()` and a dictionary.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/prompt-templates/).

## 4. Three Kinds of Templates

LangChain has three ways to write a template. The first two give you one plain prompt. The third gives you a system message and a human message. Pick a tab to see the code and what comes back.

**PromptTemplate**

**ChatPromptTemplate.from_template**

**ChatPromptTemplate.from_messages**

## 5. Template vs f-String

Both build a prompt. A template does more for you.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/prompt-templates/).

## 6. More Than One Blank

A template can have many blanks, in the system message and in the human message. You fill them all with one dictionary. The template also knows which variables it needs: `input_variables`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/prompt-templates/).

LangChain docs

[ChatPromptTemplate](https://reference.langchain.com/python/langchain_core/prompts/chat/ChatPromptTemplate)

## 7. HumanMessage or a Human Tuple?

A tuple fills the blanks in your template. A `HumanMessage` does not.

| What you write | What the model gets |
|---|---|
| `("human", "What is the capital of {state}?")` | What is the capital of Punjab? **The blank is filled.** |
| `HumanMessage(content="What is the capital of {state}?")` | What is the capital of {state}? **The blank is not filled.** |
| `HumanMessage(content=f"What is the capital of {state}?")` | What is the capital of Punjab? Python filled it, before the message was made. |

> **A HumanMessage is a finished message.** Its text is sent as it is. It has no blanks.

> **A tuple is a template message.** LangChain fills its blanks when you call `.invoke({...})`.

> **In a template with blanks,** write the human message as a tuple.

> **The chatbot loop** uses `HumanMessage(content=user_input)`. That works because Python has already put the typed text in `user_input`.

> **The long form of the tuple** is `HumanMessagePromptTemplate`. It does the same job.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/prompt-templates/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/prompt-templates/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/prompt-templates/).
