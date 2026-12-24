from studybuddy.chains import explain_chain, study_chain

result = explain_chain.invoke({
    "topic": "Machine Learning",
    "level": "college"
})

print("\n========== EXPLANATION ==========")
print(result)

topics = [
    {"topic": "Machine Learning", "level": "college"},
    {"topic": "Database Management Systems", "level": "college"},
    {"topic": "Operating Systems", "level": "college"}
]

results = study_chain.batch(
    topics,
    config={"max_concurrency": 1}
)

for topic, result in zip(topics, results):
    print("\n================================")
    print("TOPIC:", topic["topic"])
    print("REVISION POINTS:")
    print(result)