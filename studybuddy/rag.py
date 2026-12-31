
from pathlib import Path

from studybuddy.kb import get_retriever
from studybuddy.llm import get_llm, MODEL_NAME


RAG_PROMPT = """
You are StudyBuddy, a helpful AI study assistant.

Answer using ONLY the provided context.

Rules:
1. Never use outside knowledge.
2. If the answer is not supported by the context, reply exactly:
I don't know based on the provided notes.
3. Never invent facts, filenames, or page numbers.
4. Give simple, beginner-friendly answers.
5. Keep answers clear and relevant.

Context:
{context}

Question:
{question}

Answer:
"""


def rag_chain(question, k=4):
    retriever = get_retriever(k=k)
    documents = retriever.invoke(question)

    context_parts = []
    sources = []
    seen = set()

    for doc in documents:
        metadata = doc.metadata

        file_name = metadata.get("file_name") or Path(
            metadata.get("source", "Unknown source")
        ).name

        page = metadata.get("page")

        if not isinstance(page, int):
            continue

        page_number = page + 1

        context_parts.append(
            f"[Source: {file_name}, Page: {page_number}]\n"
            f"{doc.page_content}"
        )

        source_key = (file_name, page_number)

        if source_key not in seen:
            sources.append({
                "file_name": file_name,
                "page": page_number
            })
            seen.add(source_key)

    if not context_parts:
        return {
            "answer": "I don't know based on the provided notes.",
            "sources": []
        }

    context = "\n\n".join(context_parts)

    client = get_llm()

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": RAG_PROMPT.format(
                    context=context,
                    question=question
                )
            }
        ],
        temperature=0,
        max_tokens=1024
    )

    answer = response.choices[0].message.content or ""
    answer = answer.strip()

    fallback = "I don't know based on the provided notes."

    if not answer or answer.startswith("I don't know"):
        return {
            "answer": fallback,
            "sources": []
        }

    return {
        "answer": answer,
        "sources": sources
    }
