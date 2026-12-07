import chromadb


def create_vector_database(chunks, embeddings,collection_name):

    client = chromadb.Client()

    collection = client.create_collection(
        name=collection_name
    )

    collection.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=chunks,
        embeddings=embeddings
    )

    return collection