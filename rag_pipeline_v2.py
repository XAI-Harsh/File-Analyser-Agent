from document_loader import load_document
from text_splitter import split_document
from embedding_model import generate_embeddings
from vector_database import create_vector_database
from retriever import retrieve_relevant_chunks
from llm import get_llm
from pathlib import Path

def create_rag_pipeline(file_path):

    # 1. Load document
    document_text = load_document(file_path)

    # 2. Split document
    chunks = split_document(document_text)

    # 3. Generate embeddings
    embeddings = generate_embeddings(chunks)

    # 4. Store in ChromaDB
    collection_name = Path(file_path).stem
    collection_name = collection_name.replace(" ", "_")
    
    collection = create_vector_database(chunks, embeddings, collection_name)

    return collection


def ask_question(collection, question):

    # 1. Convert question into embedding
    question_embedding = generate_embeddings([question])[0]

    # 2. Retrieve relevant chunks
    relevant_chunks = retrieve_relevant_chunks(
        collection,
        question_embedding
    )

    # 3. Prepare context
    context = "\n".join(relevant_chunks)

    # 4. Connect to LLM
    model = get_llm()

    # 5. Prepare prompt
    prompt = f"""
    Answer the question using only the information provided below.

    Document information:
    {context}

    Question:
    {question}
    """

    # 6. Generate answer
    response = model.invoke(prompt)

    return response.content