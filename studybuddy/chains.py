
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm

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
