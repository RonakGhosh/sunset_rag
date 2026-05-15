
import os
from dotenv import load_dotenv

load_dotenv()

hf_token = os.getenv("HF_TOKEN")


from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS



embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={
        "token": hf_token
    }
)




def create_vectorstore(chunks):
    """
    Create FAISS vectorstore from chunks
    """

    vectorstore = FAISS.from_texts(
        texts=chunks,
        embedding=embedding_model
    )

    return vectorstore


def get_embedding_model():
    return embedding_model

