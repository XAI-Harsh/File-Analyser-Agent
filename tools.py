
from langchain.tools import tool
from rag_pipeline_v2 import ask_question
from pathlib import Path
from datetime import datetime


def create_document_tool(collection, file_path):

    @tool
    def search_document(question: str) -> str:
        """
        Search the uploaded document and return information
        relevant to the user's question.
        """

        answer = ask_question(collection, question)

        return answer

    @tool
    def get_file_metadata() -> str:
        """
        Get metadata of the uploaded file such as file name,
        type, size, and creation date and time.
        """

        path = Path(file_path)

        file_stats = path.stat()

        file_name = path.name
        file_type = path.suffix
        file_size = file_stats.st_size

        file_size_kb = round(file_size / 1024, 2)

        uploaded_time = datetime.fromtimestamp(
            file_stats.st_ctime
        ).strftime("%d-%m-%Y %I:%M:%S %p")

        metadata = f"""
        File Name: {file_name}
        File Type: {file_type}
        File Size: {file_size_kb} KB
        File Created: {uploaded_time}
        """

        return metadata

    return [search_document, get_file_metadata]
