# Loop Workflow

> Unit 4 · Workflows with LangGraph · Lesson 10  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/loop-workflow/)

## The Problem: One Try Is Not Enough

We want a LinkedIn post that follows five editorial rules. In the LangGraph docs, this shape is called **evaluator-optimizer**.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

## The Idea: Reflection

> **Definition.** **Reflection** means one step writes, another step reviews, and the review is used to rewrite. The loop repeats until the work is good enough.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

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

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

## The Stop Rule

A loop must always know when to stop.

```text
def quality_gate(state:State):
    if state["is_approved"]:
        return END
    elif state["attempt"] >=3:
        return END
    else:
        return "writer"
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

## Run It: Watch the Attempts

We start with a topic, an empty draft and attempt 0.

```text
graph = StateGraph(State)

graph.add_node("writer",writer_node)
graph.add_node("reviewer",reviewer_node)

graph.add_edge(START , "writer")

graph.add_edge("writer","reviewer")

graph.add_conditional_edges("reviewer",quality_gate)

app = graph.compile()

initial_state = {
        "topic": topic,
        "draft": "",
        "reviewer_feedback": "",
        "is_approved": False,
        "attempt": 0,
}

res = app.invoke(initial_state)
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

## Add Tools: The Writer Can Search

Some topics need fresh facts. We give the writer a search tool.

```text
search_tool = TavilySearch(max_results = 3)
tools = [search_tool]
writter_llm_with_tools = writter_llm.bind_tools(tools)
tool_node = ToolNode(tools)

def should_use_tool(state:State):
    last_message = state['messages'][-1]

    if getattr(last_message,'tool_calls',None):
        return "tools"
    return "extract_draft"
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

## Two Loops in One Graph

The new graph has a tool loop inside the review loop.

```text
graph = StateGraph(State)

graph.add_node("writer",writer_node)
graph.add_node("tools",tool_node)
graph.add_node("extract_draft",extract_draft_node)
graph.add_node("reviewer",reviewer_node)

graph.add_edge(START ,"writer")

graph.add_conditional_edges("writer",should_use_tool)

# ReAct loop: tool results go back to the writer, which then writes the post (or searches again)
graph.add_edge("tools","writer")

graph.add_edge("extract_draft","reviewer")

graph.add_conditional_edges("reviewer",should_stop_looping)
```

> **This graph is an agent.** The model decides by itself whether to use a tool, and a loop keeps running until the job is done. It is the ReAct loop from the Tool Calling lesson, now inside a graph with a reviewer.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

Code

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/loop-workflow/).
