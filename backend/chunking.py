
from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_document(text):
    """
    Split long document into overlapping chunks
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )

    chunks = splitter.split_text(text)

    return chunks

