from langchain_google_genai import ChatGoogleGenerativeAI

class SummarizerAgent:
    def __init__(self):
        # Gemini model for summarizing scientific papers
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.4)

    def summarize(self, papers_xml: str) -> str:
        """Summarize arXiv XML into a structured summary with key points."""
        prompt = (
            "You are a scientific summarizer. Given raw arXiv API XML for a set of papers,\n"
            "extract titles and authors, then produce a 3-paragraph summary plus 5 key bullets.\n\n"
            f"Input:\n{papers_xml}\n\nOutput:\n"
        )
        response = self.llm.invoke(prompt)
        return response.content  # ✅ Return plain text instead of AIMessage
