
from pydantic import BaseModel, Field, field_validator


class Flashcard(BaseModel):
    question: str = Field(description="A question about the topic")
    answer: str = Field(description="The correct answer")


class FlashcardSet(BaseModel):
    topic: str
    flashcards: list[Flashcard] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five flashcards"
    )


class QuizQuestion(BaseModel):
    question: str
    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four answer options"
    )
    correct_index: int = Field(
        ge=0,
        le=3,
        description="Index of the correct option, from 0 to 3"
    )


class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion] = Field(
        min_length=3,
        max_length=3,
        description="Exactly three quiz questions"
    )
