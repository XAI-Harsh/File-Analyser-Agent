# this v2 file is for multiple file reading and extracting data dynamically

import os
from pathlib import Path

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

from langchain_openai import ChatOpenAI
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.tools import tool
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain.agents import create_agent

from langchain_community.document_loaders import PyPDFLoader
load_dotenv()

BASE_DIR = Path(__file__).parent
DOCUMENTS_DIR = BASE_DIR / "documents"

model = ChatOpenAI(
    model="openai/gpt-oss-20b",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

class LocalEmbeddings(Embeddings):
    def __init__(self):
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def embed_documents(self, texts):
        return self.model.encode(texts).tolist()

    def embed_query(self, text):
        return self.model.encode(text).tolist()

def load_document(file_path):
  #.suffix gets the file extension.
    extension = file_path.suffix.lower()

   
    
    if extension == ".txt":
        text = file_path.read_text(encoding="utf-8")

        return [
            Document(
                page_content=text,
                metadata={"source": file_path.name}
            )
        ]

    elif extension == ".pdf":
        loader = PyPDFLoader(str(file_path))
        return loader.load()

    else:
        raise ValueError("Unsupported file format.")

def create_file_agent(file_path):
#This works for TXT files, but not PDFs.
#so for this we have created a functin above to check the extention 
    # document_text = file_path.read_text(encoding="utf-8")   

    # document = Document(
    #     page_content=document_text,
    #     metadata={"source": file_path.name}
    # )

    documents= load_document(file_path)
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    embeddings = LocalEmbeddings()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="uploaded_file"
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    @tool
    def search_uploaded_file(question: str) -> str:
        """Search the currently uploaded file for relevant information."""

        results = retriever.invoke(question)

        if not results:
            return "No relevant information found."

        return "\n\n".join(
            result.page_content for result in results
        )

    agent = create_agent(
        model=model,
        tools=[search_uploaded_file],
        system_prompt="""
        You are a professional document analysis assistant.

        Use the search_uploaded_file tool to answer questions
        about the currently uploaded document.

        Answer only using information returned by the tool.
        If information is unavailable, clearly say so.
        Never invent information.
        """
    )

    return agent


while True:

    file_name = input(
        "\nEnter file name (or type exit): "
    )

    if file_name.lower() == "exit":
        break

    file_path = (DOCUMENTS_DIR / file_name).resolve()

    if DOCUMENTS_DIR.resolve() not in file_path.parents:
        print("Access denied.")
        continue

    if not file_path.is_file():
        print("File not found. Please check the file name.")
        continue

    try:
        agent = create_file_agent(file_path)
        print(f"\nFile loaded successfully: {file_name}")

        while True:

            question = input(
                "\nAsk a question (or type 'new' for another file): "
            )

            if question.lower() == "new":
                break

            if question.lower() == "exit":
                raise SystemExit

            result = agent.invoke({
                "messages": [
                    {"role": "user", "content": question}
                ]
            })

            print("\nAI Agent Response:")
            print(result["messages"][-1].content)

    except UnicodeDecodeError:
        print("This file cannot be read as UTF-8 text.")

    except Exception as error:
        print("Something went wrong:", error)
