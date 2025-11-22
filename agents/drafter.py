from langchain_google_genai import ChatGoogleGenerativeAI

class DrafterAgent:
    def __init__(self):
        # Gemini model for drafting technical blog posts
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.4)

    def draft(self, topic: str, summary: str) -> str:
        """Generate a long-form technical blog post in Markdown format."""
        prompt = (
            f"Write a long-form technical blog post about '{topic}'. "
            "Use the following summary as the basis. Include an introduction, background, "
            "two technical sections, and a conclusion. Include references to the summarized findings.\n\n"
            f"Summary:\n{summary}\n\nOutput (Markdown):"
        )
        response = self.llm.invoke(prompt)
        return response.content 