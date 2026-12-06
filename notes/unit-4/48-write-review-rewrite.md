# Write, Review, Rewrite

> Unit 4 · Agents with LangGraph · Lesson 12  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/write-review-rewrite/)

## The Problem: One Try Is Not Enough

We want a LinkedIn post that follows five editorial rules. In the LangGraph docs, this shape is called **evaluator-optimizer**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/write-review-rewrite/).

## The Idea: Reflection

> **Definition.** **Reflection** means one step writes, another step reviews, and the review is used to rewrite. The loop repeats until the work is good enough.

| State key | Who writes it | What it holds |
|---|---|---|
| `topic` | you, at the start | what the post is about |
| `draft` | writer | the latest version of the post |
| `attempt` | writer | how many drafts so far |
| `reviewer_feedback` | reviewer | what to fix |
| `is_approved` | reviewer | true or false |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/write-review-rewrite/).

## The Writer and the Reviewer

Each node has one job, and its own temperature.

```text
def writer_node(state:State)->dict:
    """Write the post on give topic and also improve if any feedback is there?"""
    attempt = state.get("attempt",0) +1
    chain = writter_prompt | writter_llm | parser
    response =  chain.invoke({
                        "topic":state["topic"],
                        "draft":state["draft"] ,
                        "feedback":state["reviewer_feedback"]})

    return {"draft":response,"attempt":attempt}

class ReviewerFeedBack(BaseModel):
    is_approved : bool = Field(description="Weather Draft is approved or not")
    feedback:str=Field(description="Feedback of draft to improve")
structured_reviewer = reviewer_llm.with_structured_output(ReviewerFeedBack)

def reviewer_node(state:State)->dict:
    draft = state["draft"]
    topic = state["topic"]
    chain = reviewer_prompt | structured_reviewer
    response = chain.invoke({"draft":draft,"topic":topic})

    return {"reviewer_feedback":response.feedback,"is_approved":response.is_approved }
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/write-review-rewrite/).

## The Stop Rule

A loop must always know when to stop.

| Situation | quality_gate returns | So the graph… |
|---|---|---|
| the reviewer approved | `END` | stops, with a good draft |
| not approved, but `attempt` is 3 or more | `END` | stops anyway, with the best draft so far |
| not approved, fewer than 3 attempts | `"writer"` | loops: the writer rewrites |

```text
def quality_gate(state:State):
    if state["is_approved"]:
        return END
    elif state["attempt"] >=3:
        return END
    else:
        return "writer"
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/write-review-rewrite/).
