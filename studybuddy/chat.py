
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from studybuddy.llm import get_llm

SYSTEM_PROMPT = """
You are StudyBuddy, a friendly AI study assistant.
Explain concepts in simple language.
Encourage learners and give useful examples.
At the end of explanations, ask a check-your-understanding question.
Remember information using the conversation history.
"""

def trim_history(history, keep_last=4):
    return [history[0]] + history[-keep_last:]


def chat(history, user_text):
    if not history:
        history = [SystemMessage(content=SYSTEM_PROMPT)]

    history.append(HumanMessage(content=user_text))

    llm = get_llm()
    response = llm.invoke(history)

    reply = response.content
    history.append(AIMessage(content=reply))

    return reply, history


if __name__ == "__main__":
    history = [SystemMessage(content=SYSTEM_PROMPT)]

    print("\n========== STUDYBUDDY CHAT ==========")
    print("Commands: /trim, /reset, /exit")

    while True:
        user_text = input("\nYou: ").strip()

        if not user_text:
            continue

        if user_text.lower() == "/exit":
            print("Goodbye! Keep learning!")
            break

        if user_text.lower() == "/trim":
            history = trim_history(history, keep_last=4)
            print("Conversation history trimmed!")
            continue

        if user_text.lower() == "/reset":
            history = [SystemMessage(content=SYSTEM_PROMPT)]
            print("Conversation reset!")
            continue

        reply, history = chat(history, user_text)
        print("\nStudyBuddy:", reply)
