
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

# Get the AI model
llm = get_llm()

# STEP 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly teacher. Explain topics to a {level} learner in under 120 words using simple language."),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# STEP 2: Convert explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# STEP 3: Generate five structured flashcards
def make_flashcards(topic):
    card_maker = get_llm().with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}. "
        "Each card must have a short question and a clear one-line answer."
    )

    return result


# STEP 4: Generate three structured quiz questions
def make_quiz(topic):
    quiz_maker = get_llm().with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"Create exactly 3 beginner-friendly quiz questions about {topic}. "
        "Each question must have exactly 4 options. "
        "Give the correct answer index between 0 and 3."
    )

    for question in result.questions:
        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index!")

    return result


# TEST: Day 4 and Day 5
if __name__ == "__main__":

    # Day 4 test
    topics = [
        {"level": "college", "topic": "tokens"},
        {"level": "college", "topic": "temperature in LLMs"},
        {"level": "college", "topic": "context window"}
    ]

    results = study_chain.batch(topics)

    for topic, result in zip(topics, results):
        print("\nTOPIC:", topic["topic"])
        print("REVISION POINTS:")
        print(result)
        print("-" * 50)

    # Day 5 flashcard test
    print("\nDAY 5 - FLASHCARDS")
    flashcards = make_flashcards("Prompt Templates")

    for card in flashcards.cards:
        print("\nQ:", card.question)
        print("A:", card.answer)

        # Day 5 interactive quiz test
    print("\nDAY 5 - QUIZ")
    quiz = make_quiz("Prompt Templates")
    score = 0

    for i, question in enumerate(quiz.questions, start=1):
        print(f"\nQuestion {i}: {question.question}")

        for index, option in enumerate(question.options):
            print(f"{index + 1}. {option}")

        while True:
            try:
                answer = int(input("Your answer (1-4): ")) - 1
                if 0 <= answer <= 3:
                    break
                print("Choose a number from 1 to 4.")
            except ValueError:
                print("Please enter a number.")

        if answer == question.correct_index:
            print("Correct!")
            score += 1
        else:
            print("Incorrect.")
            print("Correct answer:", question.options[question.correct_index])

    print(f"\nYour final score: {score}/{len(quiz.questions)}")