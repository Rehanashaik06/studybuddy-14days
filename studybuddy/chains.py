
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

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


# TEST: Run on three topics using batch()
if __name__ == "__main__":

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
