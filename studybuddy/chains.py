
from studybuddy.llm import get_llm, MODEL_NAME


def generate_response(prompt):
    client = get_llm()

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=1024
    )

    return response.choices[0].message.content
