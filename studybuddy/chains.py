from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from studybuddy.llm import get_llm
from .schemas import FlashcardSet, QuizSet

llm = get_llm()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful teacher. Explain the topic clearly according to the student's level. Give suitable examples."),
    ("human", "Topic: {topic}\nLevel: {level}")
])

revision_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a study assistant. Convert the explanation into exactly three short revision points."),
    ("human", "Topic: {topic}\nExplanation: {explanation}")
])

explain_chain = explain_prompt | llm | StrOutputParser()

study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    | revision_prompt
    | llm
    | StrOutputParser()
)

def make_flashcards(topic):
    llm = get_llm()

    structured_llm = llm.with_structured_output(FlashcardSet)

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an expert teacher. Generate exactly five "
            "useful flashcards about the given topic. "
            "Each flashcard must have a question and answer."
        ),
        ("human", "Topic: {topic}")
    ])

    chain = prompt | structured_llm

    return chain.invoke({"topic": topic})


def make_quiz(topic):
    llm = get_llm()

    structured_llm = llm.with_structured_output(QuizSet)

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an expert quiz creator. Generate exactly "
            "three multiple-choice questions about the topic. "
            "Each question must have exactly four options. "
            "The correct_index must be between 0 and 3."
        ),
        ("human", "Topic: {topic}")
    ])

    chain = prompt | structured_llm

    result = chain.invoke({"topic": topic})

    if len(result.questions) != 3:
        raise ValueError("Exactly three questions are required")

    for question in result.questions:
        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index")

    return result
