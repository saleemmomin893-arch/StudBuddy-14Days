
from studybuddy.rag import rag_chain

questions = [
    "What is Machine Learning?",
    "What are the different types of Machine Learning?",
    "What is supervised learning?",
    "What is unsupervised learning?",
    "What is reinforcement learning?",
    "Who invented the internet?",
    "What is the population of Japan in 2026?"
]

for index, question in enumerate(questions, start=1):

    print("\n" + "=" * 60)
    print(f"QUESTION {index}: {question}")

    result = rag_chain(question)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    if result["sources"]:
        for source in result["sources"]:
            print(
                f"- {source['file_name']}, "
                f"Page {source['page']}"
            )
    else:
        print("No sources found.")
