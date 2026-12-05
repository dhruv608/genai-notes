# Your First Chatbot

> Unit 2 · Build with LangChain · Lesson 8  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/your-first-chatbot/)

## What Is a Chatbot?

You already use chatbots, like ChatGPT. You type a message, you get an answer, and you can keep going. In this lesson you build a small one that runs in the terminal.

> **Definition.** A **chatbot** is a loop. It asks you for a message, sends it to the model, shows the answer, and asks again.

```text
welcome to chatbot type exit to quit
You : ask any think: What is the capital of India?
Bot: The capital of India is New Delhi.
You : ask any think: What is 5 plus 3?
Bot: 5 plus 3 is 8.
You : ask any think: exit
```

> **A chatbot is a loop.** The same four steps repeat. In code, that loop is a `while` loop.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/your-first-chatbot/).

## The Code

The whole chatbot is a few lines. Run it, type a question, and type `exit` to stop.

```text
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model("mistralai:mistral-small-2603", temperature=0.7)

print("welcome to chatbot type exit to quit")

while True:
    user_input = input("You : ask any think: ")
    if user_input == "exit":
        break

    response = model.invoke(user_input)

    print(f"Bot: {response.content}")
```

> **The model is created once,** before the loop. The loop only asks and answers.

> **This chatbot has no memory yet.** Every question goes to the model on its own. The next lesson fixes that.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/your-first-chatbot/).
