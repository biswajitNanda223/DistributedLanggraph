from langchain_google_genai import ChatGoogleGenerativeAI

class ReviewerAgent:
    def __init__(self):
        # Gemini model for reviewing technical content
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.4)

    def review(self, draft_markdown: str) -> str:
        """Review and improve a technical draft, return final post and changelog."""
        prompt = (
            "You are an expert technical editor. Review the following draft for accuracy, clarity, and style. "
            "Return the edited final post and a short changelog of changes. Format output as:\n\n"
            "FINAL_POST:\n<markdown text>\n\nCHANGELOG:\n- ...\n\n"
            f"Draft:\n{draft_markdown}\n\n"
        )
        response = self.llm.invoke(prompt)
        return response.content  #  Return plain text instead of AIMessage