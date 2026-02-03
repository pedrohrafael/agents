import os
from tavily import TavilyClient
from typing import Type
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class TavilySearch(BaseModel):
    """Search the web using Tavily."""
    query: str = Field(..., description="The query to perform web searches.")


class TavilySearchTool(BaseTool):

    name: str = "Tavily Web Search"
    description: str = (
        "Tool used to perform web searches using the Tavily service."
    )
    
    args_schema: Type[BaseModel] = TavilySearch
    
    def _run(self, query: str) -> str:
        tavily_client = TavilyClient(api_key=os.getenv('TAVILY_API_KEY'))
        response = tavily_client.search(
            query=query,
            search_depth='advanced',  # ou "advanced"
            include_answer=True,      # retorna um resumo gerado por LLM
            max_results=1,
        )

        results = [
            f"- {r['content']} [{r['url']}]"
            for r in response["results"]
        ]
        return "\n".join(results)