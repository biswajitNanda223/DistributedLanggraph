from langgraph.graph import StateGraph, END
from workflows.tasks import (
    fetch_papers_task,
    summarize_task,
    draft_task,
    review_task,
)

# Step 1: Fetch papers

def fetch_papers(state):
    topic = state["topic"]
    papers_xml = fetch_papers_task.delay(topic).get(timeout=60)
    return {**state, "papers": papers_xml}

# Step 2: Summarize papers
def summarize_papers(state):
    summary = summarize_task.delay(state["papers"]).get(timeout=60)
    return {**state, "summary": summary}

# Step 3: Draft blog post
def draft_post(state):
    draft = draft_task.delay(state["topic"], state["summary"]).get(timeout=120)
    return {**state, "draft": draft}

# Step 4: Review and finalize
def review_post(state):
    final_post = review_task.delay(state["draft"]).get(timeout=120)
    return {**state, "final_post": final_post}

# Build LangGraph workflow
graph = StateGraph(dict)
graph.add_node("fetch", fetch_papers)
graph.add_node("summarize", summarize_papers)
graph.add_node("draft", draft_post)
graph.add_node("review", review_post)

graph.set_entry_point("fetch")

graph.add_edge("fetch", "summarize")
graph.add_edge("summarize", "draft")
graph.add_edge("draft", "review")
graph.add_edge("review", END)

workflow = graph.compile()