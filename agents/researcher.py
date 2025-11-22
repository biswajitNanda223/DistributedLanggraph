import os
import requests
from langchain_google_genai import ChatGoogleGenerativeAI

class ResearchAgent:
    def __init__(self):
        # ChatGoogleGenerativeAI automatically uses GOOGLE_API_KEY from env
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.4)

    def search(self, query: str) -> str:
        """Fetch top research papers from arXiv (real API)"""
        q = query.replace(" ", "+")
        url = f"http://export.arxiv.org/api/query?search_query=all:{q}&max_results=3"
        resp = requests.get(url, timeout=15)
        resp.raise_for_status()
        return resp.text 

    def analyze(self, text: str) -> str:
        """Summarize research results using Gemini"""
        prompt = (
            f"Summarize the following research results concisely:\n\n{text}\n\n"
            "Provide key findings and 3 bullets for implications."
        )
        response = self.llm.invoke(prompt)
        return response.content  
