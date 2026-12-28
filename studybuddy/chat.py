from studybuddy.llm import get_llm, MODEL_NAME


SYSTEM_PROMPT = """
You are StudyBuddy, a friendly and patient AI study assistant.
Explain concepts in simple beginner-friendly language.
Use examples when helpful.
Keep answers clear and organized.
Help students understand topics rather than just memorize answers.
"""


def get_response(messages):
    client = get_llm()

    conversation = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ] + messages[-20:]

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=conversation,
        temperature=0.7,
        max_tokens=1024
    )

    return response.choices[0].message.content