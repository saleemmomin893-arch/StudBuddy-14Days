
from studybuddy.chains import make_flashcards, make_quiz

topic = "Machine Learning"

print("\n========== FLASHCARD GENERATION ==========\n")

flashcard_set = make_flashcards(topic)

for i, card in enumerate(flashcard_set.flashcards, start=1):
    print(f"\nFlashcard {i}")
    print("Question:", card.question)
    print("Answer:", card.answer)

print("\n========== QUIZ GENERATION ==========\n")

quiz = make_quiz(topic)
score = 0

for i, question in enumerate(quiz.questions, start=1):
    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index + 1}. {option}")

    while True:
        try:
            answer = int(input("Your answer (1-4): "))

            if 1 <= answer <= 4:
                break

            print("Please enter a number between 1 and 4.")

        except ValueError:
            print("Please enter a valid number.")

    selected_index = answer - 1

    if selected_index == question.correct_index:
        print("Correct!")
        score += 1
    else:
        print(
            "Incorrect! Correct answer:",
            question.options[question.correct_index]
        )

print("\n========== QUIZ RESULT ==========")
print(f"Your score: {score}/{len(quiz.questions)}")
