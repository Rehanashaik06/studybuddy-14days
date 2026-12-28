
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Get the AI model
llm = get_llm()


# STEP 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a friendly teacher. Explain topics to a {level} "
        "learner in under 120 words using simple language."
    ),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# STEP 2: Convert explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly 3 short "
    "revision bullet points:\n\n{text}"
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


# STEP 5: Day 08 - Document Summarisation
summarise_prompt = ChatPromptTemplate.from_template(
    """
    Summarise the following content for a beginner.

    Instructions:
    - Use simple and clear language.
    - Include the most important ideas.
    - Organise the summary into 5 bullet points.
    - Do not add information that is not in the source.

    Content:
    {text}
    """
)

summarise_chain = (
    summarise_prompt
    | llm
    | StrOutputParser()
)


# STUFF SUMMARISATION
def summarise_stuff(documents):
    """Combine all document text into one prompt and summarise it."""

    if not documents:
        raise ValueError("No documents provided for summarisation.")

    combined_text = "\n\n".join(
        document.page_content for document in documents
    )

    return summarise_chain.invoke({"text": combined_text})


# MAP-REDUCE SUMMARISATION

def summarise_map_reduce(documents):
    """Summarise documents using a limited number of map-reduce calls."""

    if not documents:
        return "No PDF documents found."

    # Combine document pages
    full_text = "\n\n".join(
        doc.page_content for doc in documents
        if doc.page_content.strip()
    )

    if not full_text:
        return "The PDF contains no readable text."

    # Split into chunks of approximately 6000 characters
    chunk_size = 6000
    chunks = [
        full_text[i:i + chunk_size]
        for i in range(0, len(full_text), chunk_size)
    ]

    # Limit mapping to 3 chunks to reduce API calls
    chunks = chunks[:3]

    # MAP: Summarise each chunk
    map_results = summarise_chain.batch(
        [{"text": chunk} for chunk in chunks]
    )

    # REDUCE: Combine the individual summaries
    combined_summaries = "\n\n".join(map_results)

    final_summary = summarise_chain.invoke({
        "text": (
            "Create one clear, complete summary from these "
            "individual summaries:\n\n"
            + combined_summaries
        )
    })

    return final_summary



# TEST: Day 4, Day 5 and Day 8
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
            print(
                "Correct answer:",
                question.options[question.correct_index]
            )

    print(f"\nYour final score: {score}/{len(quiz.questions)}")
