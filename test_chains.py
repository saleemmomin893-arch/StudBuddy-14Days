from studybuddy.chains import explain_chain, study_chain

topic = "Machine Learning"
level = "Beginner"

print("\n========== EXPLANATION ==========\n")

explanation = explain_chain.invoke({
    "topic": topic,
    "level": level
})

print(explanation)

print("\n========== REVISION POINTS ==========\n")

revision = study_chain.invoke({
    "topic": topic,
    "level": level
})

print(revision)