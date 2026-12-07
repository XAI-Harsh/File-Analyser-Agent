def retrieve_relevant_chunks(collection, question_embedding, number_of_results=3):

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=number_of_results
    )

    relevant_chunks = results["documents"][0]

    return relevant_chunks