from studybuddy.llm import get_llm

personalities = [
    "You are a patient teacher.",
    "You are a strict examiner.",
    "You are a friendly teacher who explains using cricket examples."
]

question = "Explain what an LLM is in 3 short lines."

for personality in personalities:
    print("\nPERSONALITY:", personality)

    llm = get_llm(temperature=1)

    reply = llm.invoke([
        ("system", personality),
        ("human", question)
    ])

    print(reply.content)