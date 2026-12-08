from langchain.agents import create_agent
from llm import get_llm
from tools import create_document_tool


def create_document_agent(collection,file_path):
    
    prompt = """
        You are a professional document analyst.

        You have access to two tools:

        1. search_document:
        Use this tool to answer questions about the contents
        of the uploaded document.

        2. get_file_metadata:
        Use this tool to answer questions about file information
        such as file name, type, size, and creation date.

        Always use the appropriate tool based on the user's question.
        Analyse the tool results and answer accurately.
        Never invent information.
        """
    # 1. Get the LLM and create agent
    model = get_llm()

    # 2. Create the document-search tool
    tools = create_document_tool(collection, file_path)

    # 3. Create the Agent
    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=prompt
    )

    return agent