

\# Day 5/14 - Structured Outputs, Flashcards and Quiz Generation



\## What I learned



\- Pydantic models for structured data validation.

\- Flashcard generation using LangChain.

\- Multiple-choice quiz generation.

\- Structured LLM outputs using `with\_structured\_output()`.

\- Validating quiz options and correct answer indexes.

\- Taking user input and calculating quiz scores.



\## Files created or updated



\- `studybuddy/schemas.py`

\- `studybuddy/chains.py`

\- `test\_day05.py`



\## Features implemented



\### 1. Flashcard Generator

\- Accepts a topic.

\- Generates exactly five flashcards.

\- Each flashcard contains a question and answer.



\### 2. Quiz Generator

\- Generates exactly three questions.

\- Each question contains four options.

\- Validates the correct answer index from 0 to 3.



\### 3. Terminal Quiz

\- Displays questions and options.

\- Accepts user answers.

\- Checks answers and calculates the final score.



\## Testing



Topic: Machine Learning



\- Flashcards generated: 5

\- Quiz questions generated: 3

\- Quiz score: 3/3

\- Result: Successfully tested.



\## Key takeaway



Today I learned how to make LLM responses structured and validated using Pydantic and LangChain.



