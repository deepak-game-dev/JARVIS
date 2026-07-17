from services.internet_service import InternetService
from services.ai_service import AIService


class ResearchService:

    def __init__(self):

        self.internet = InternetService()

        self.ai = AIService()

    def research(self, query: str):

        use_internet = self.ai.needs_internet(query)

        if not use_internet:

            answer = self.ai.chat(query)

            return {
                "success": True,
                "mode": "ai",
                "summary": answer,
                "sources": []
            }

        search = self.internet.search(query)

        context = ""

        for item in search.get("results", []):

            context += f"""
    Title: {item.get("title")}

    URL: {item.get("url")}

    Content:
    {item.get("content")}

    -------------------------
    """

        prompt = f"""
    You are JARVIS.

    Using ONLY the search results below,
    answer the user's question.

    Question:

    {query}

    Search Results:

    {context}

    Provide a detailed answer.
    """

        summary = self.ai.chat(prompt)

        return {

            "success": True,

            "mode": "internet",

            "summary": summary,

            "sources": [

                {
                    "title": r["title"],
                    "url": r["url"]
                }

                for r in search.get("results", [])
            ]
        }