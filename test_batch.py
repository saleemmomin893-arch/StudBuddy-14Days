from studybuddy.chains import explain_chain

topics = [
    {"topic": "Machine Learning", "level": "Beginner"},
    {"topic": "DBMS", "level": "Beginner"},
    {"topic": "Operating Systems", "level": "Beginner"}
]

results = explain_chain.batch(topics)

for topic, result in zip(topics, results):
    print("\nTopic:", topic["topic"])
    print(result)