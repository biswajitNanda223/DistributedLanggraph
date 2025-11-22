from infra.celeryconfig import celery_app as app
from agents.researcher import ResearchAgent
from agents.summarizer import SummarizerAgent
from agents.drafter import DrafterAgent
from agents.reviewer import ReviewerAgent

# Instantiate agents once for reuse
researcher = ResearchAgent()
summarizer = SummarizerAgent()
drafter = DrafterAgent()
reviewer = ReviewerAgent()

@app.task(name="langgraph.fetch_papers")
def fetch_papers_task(query: str) -> str:
    """Fetch research papers from arXiv."""
    return researcher.search(query)  

@app.task(name="langgraph.summarize")
def summarize_task(papers_xml: str) -> str:
    """Summarize research papers into structured content."""
    return summarizer.summarize(papers_xml)  

@app.task(name="langgraph.draft")
def draft_task(topic: str, summary: str) -> str:
    """Draft a long-form technical blog post."""
    return drafter.draft(topic, summary)  

@app.task(name="langgraph.review")
def review_task(draft_markdown: str) -> str:
    """Review and improve the draft blog post."""
    return reviewer.review(draft_markdown) 