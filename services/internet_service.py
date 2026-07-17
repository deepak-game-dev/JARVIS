import os

from tavily import TavilyClient


class InternetService:

    def __init__(self):

        self.client = TavilyClient(
            api_key=os.getenv("TAVILY_API_KEY")
        )

    def search(
        self,
        query: str,
        max_results: int = 5
    ):

        response = self.client.search(

            query=query,

            max_results=max_results,

            search_depth="advanced"

        )

        return response