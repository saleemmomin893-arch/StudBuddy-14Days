
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


PERSIST_DIRECTORY = "chroma_db"
COLLECTION_NAME = "studybuddy"


def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(docs)
    return chunks


def get_embeddings():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


def build_index(docs):
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIRECTORY
    )

    if vector_store._collection.count() == 0:
        vector_store.add_documents(docs)
        print(f"Added {len(docs)} documents to ChromaDB.")
    else:
        print("ChromaDB already contains documents. Skipping insertion.")

    return vector_store


def get_retriever(k=4, search_type="similarity"):
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIRECTORY
    )

    if search_type == "mmr":
        search_kwargs = {
            "k": k,
            "fetch_k": max(20, k * 4),
            "lambda_mult": 0.5
        }
    else:
        search_kwargs = {"k": k}

    retriever = vector_store.as_retriever(
        search_type=search_type,
        search_kwargs=search_kwargs
    )

    return retriever
