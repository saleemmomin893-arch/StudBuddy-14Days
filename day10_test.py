
from pathlib import Path
from langchain_core.documents import Document

from studybuddy.kb import (
    split_docs,
    build_index,
    get_retriever
)

file_path = Path("data/machine_learning.txt")

text = file_path.read_text(encoding="utf-8")

docs = [
    Document(
        page_content=text,
        metadata={
            "source": str(file_path),
            "page": "N/A (TXT file)"
        }
    )
]

chunks = split_docs(docs)

print("Total chunks:", len(chunks))

vector_store = build_index(chunks)

questions = [
    "What is Machine Learning?",
    "What are the different types of Machine Learning?",
    "What is supervised learning?",
    "What is unsupervised learning?",
    "What is reinforcement learning?"
]

retriever = get_retriever(k=2)

for i, question in enumerate(questions, start=1):
    print(f"\nQuestion {i}: {question}")

    results = retriever.invoke(question)

    for result in results:
        print("\nRetrieved passage:")
        print(result.page_content)

        print("Source:", result.metadata.get("source"))
        print("Page:", result.metadata.get("page"))
