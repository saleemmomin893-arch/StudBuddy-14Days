
from studybuddy.kb import get_retriever

questions = [
    "What is Machine Learning?",
    "What are the different types of Machine Learning?",
    "What is supervised learning?",
    "What is unsupervised learning?",
    "What is reinforcement learning?"
]

configurations = [
    ("similarity", 2),
    ("similarity", 6),
    ("mmr", 2),
    ("mmr", 6)
]

for search_type, k in configurations:

    print("\n" + "=" * 65)
    print(f"SEARCH TYPE: {search_type.upper()} | K: {k}")
    print("=" * 65)

    retriever = get_retriever(
        k=k,
        search_type=search_type
    )

    for i, question in enumerate(questions, start=1):

        print(f"\nQuestion {i}: {question}")

        results = retriever.invoke(question)

        for j, result in enumerate(results, start=1):
            print(f"\nResult {j}:")
            print(result.page_content)
            print("Source:", result.metadata.get("source"))
            print("Page:", result.metadata.get("page"))
