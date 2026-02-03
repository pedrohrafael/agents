# src/financial_researcher/crew.py
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
# from crewai_tools import TavilySearchTool


import os
from tavily import TavilyClient
from crewai.tools import tool

tavily = TavilyClient(api_key=os.getenv('TAVILY_API_KEY'))

@tool("Web searcher from tavily")
def TavilySearchTool(query: str) -> str:
    """Search the web using Tavily (optimized for LLMs).
    Args:
        query: The search query.
        max_results: Max results to return
    """
    response = tavily.search(
        query=query,
        search_depth='advanced',  # ou "advanced"
        include_answer=True,        # retorna um resumo gerado por LLM
        max_results=1,
    )

    results = [
        f"- {r['content']} [{r['url']}]"
        for r in response["results"]
    ]
    return "\n".join(results)


@CrewBase
class ResearchCrew():
    """Research crew for comprehensive topic analysis and reporting"""

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],
            verbose=True,
            tools=[TavilySearchTool],
        )

    @agent
    def analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['analyst'],
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task']
        )

    @task
    def analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['analysis_task'],
            output_file='output/report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the research crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )