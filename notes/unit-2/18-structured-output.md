# Structured Output

> Unit 2 · Build with LangChain · Lesson 11  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/structured-output/)

## 1. What Is Structured Output?

Structured output means the reply follows a **schema** you define: exact fields and types, **checked for you**. The **JsonOutputParser** from the last tab gives a dict too, but it has no rules.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/structured-output/).

## 2. You Define the Schema

> **Definition.** **Pydantic** lets you write the schema as a class. The result is an **object with exactly these fields** and types.

```text
class UserProfile(BaseModel):
    name: str = Field(description="Full name of the user")
    age: int = Field(description="Age in years as an integer")
    is_student: bool = Field(description="True if the person is studying, else False")
    skills: list[str] = Field(description="List of technical skills")
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/structured-output/).

## 3. Two Ways to Get It

Both give you a checked `UserProfile`. The difference is **where the schema goes**.

**PydanticOutputParser**

**with_structured_output**

LangChain docs

[Structured output (with_structured_output)](https://docs.langchain.com/oss/python/langchain/models#structured-output)

[PydanticOutputParser](https://reference.langchain.com/python/langchain_core/output_parsers/pydantic/PydanticOutputParser)

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/structured-output/).
