from langchain.agents import create_agent
from llm import get_llm
from tools import create_document_tool


def create_document_agent(collection):

    # 1. Get the LLM
    model = get_llm()

    # 2. Create the document-search tool
    search_tool = create_document_tool(collection)

    # 3. Create the Agent
    agent = create_agent(
        model=model,
        tools=[search_tool],
        system_prompt="""
        You are a professional document analyst.

        When the user asks a question about the uploaded document:
        1. Use the search_document tool.
        2. Analyse the information returned by the tool.
        3. Answer based on the document.
        4. Never invent information.
        """
    )

    return agent