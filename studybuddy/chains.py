
import time

from groq import RateLimitError
from studybuddy.llm import get_llm, MODEL_NAME
from studybuddy.schemas import FlashcardSet


def generate_response(prompt, max_tokens=1024):
    client = get_llm()

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=max_tokens
        )

        return response.choices[0].message.content

    except RateLimitError as e:
        raise RuntimeError(
            "Groq rate limit reached. Please wait and try again. "
            "Check https://console.groq.com/settings/limits"
        ) from e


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


def split_text(text, chunk_size=6000):
    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]


def summarise_chain(documents, method="stuff"):

    if not documents:
        return "No documents found to summarise."

    text = "\n\n".join(
        doc.page_content for doc in documents
    )

    if not text.strip():
        return "No content available to summarise."

    if method == "stuff":

        prompt = (
            "Summarise the following content clearly. "
            "Include important concepts, definitions and examples. "
            "Use simple language.\n\n"
            + text
        )

        return generate_response(prompt)

    elif method == "map_reduce":

        chunks = split_text(text, chunk_size=6000)

        partial_summaries = []

        for index, chunk in enumerate(chunks, 1):

            if index > 1:
                print(f"Waiting before processing chunk {index}...")
                time.sleep(15)

            print(f"Processing chunk {index}/{len(chunks)}...")

            prompt = (
                f"Summarise part {index} of this document. "
                "Preserve important facts, definitions and concepts. "
                "Use concise language:\n\n"
                + chunk
            )

            summary = generate_response(prompt, max_tokens=512)

            partial_summaries.append(summary)

        print("Combining partial summaries...")

        time.sleep(15)

        combined_summaries = "\n\n".join(partial_summaries)

        final_prompt = (
            "Combine these partial summaries into one complete "
            "and well-organised summary. Remove repetition and "
            "preserve important information. Use headings and "
            "simple language:\n\n"
            + combined_summaries
        )

        return generate_response(final_prompt, max_tokens=2048)

    elif method == "refine":

        chunks = split_text(text, chunk_size=6000)

        print(f"Total chunks: {len(chunks)}")

        summary = generate_response(
            "Create a clear and concise summary of this content. "
            "Preserve important concepts and examples:\n\n"
            + chunks[0],
            max_tokens=512
        )

        for index, chunk in enumerate(chunks[1:], 2):

            print(f"Refining summary with chunk {index}/{len(chunks)}...")

            time.sleep(15)

            prompt = (
                "Improve the existing summary using the new content. "
                "Preserve important information and remove repetition.\n\n"
                "EXISTING SUMMARY:\n"
                + summary
                + "\n\nNEW CONTENT:\n"
                + chunk
            )

            summary = generate_response(prompt, max_tokens=1024)

        return summary

    else:
        raise ValueError(
            "Method must be 'stuff', 'map_reduce' or 'refine'"
        )
