from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_document(document_text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_text(document_text)

    return chunks