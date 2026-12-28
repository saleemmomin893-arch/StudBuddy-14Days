
import json
from studybuddy.llm import get_llm, MODEL_NAME
from studybuddy.schemas import FlashcardSet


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


class StudyChain:

    def invoke(self, inputs):
        topic = inputs["topic"]
        level = inputs.get("level", "Beginner")

        prompt = (
            f"Explain {topic} to a {level} student. "
            "Use simple language, headings and examples."
        )

        explanation = generate_response(prompt)

        return {"explanation": explanation}


study_chain = StudyChain()


def make_flashcards(topic):
    client = get_llm()

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "Generate exactly five educational flashcards. "
                    "Return valid JSON with keys topic and flashcards. "
                    "Each flashcard must contain question and answer."
                )
            },
            {
                "role": "user",
                "content": f"Create five beginner-friendly flashcards about {topic}."
            }
        ],
        temperature=0.5,
        max_tokens=1500,
        response_format={"type": "json_object"}
    )

    content = response.choices[0].message.content

    return FlashcardSet.model_validate_json(content)
