from langchain.tools import tool
from rag_pipeline_v2 import ask_question


def create_document_tool(collection):

    @tool
    def search_document(question: str) -> str:
        """
        Search the uploaded document and return information
        relevant to the user's question.
        """

        answer = ask_question(collection, question)

        return answer

    return search_document