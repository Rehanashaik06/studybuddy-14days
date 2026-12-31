
from studybuddy.rag import initialize_rag, ask_notes


print("\n" + "=" * 65)
print("STUDYBUDDY - DAY 11: RAG EXPERIMENT")
print("=" * 65)

print("\nInitializing RAG...")
rag_chain, retriever = initialize_rag()

# Five questions that our documents should answer
answerable_questions = [
    "What is a large language model?",
    "How are large language models trained?",
    "What is the role of tokenization?",
    "What is a transformer?",
    "What is generative artificial intelligence?"
]

# Two questions that our documents are not expected to answer
unanswerable_questions = [
    "What is the capital of Japan?",
    "Who won the FIFA World Cup in 1998?"
]

print("\n" + "=" * 65)
print("EXPERIMENT 1: ANSWERABLE QUESTIONS")
print("=" * 65)

for index, question in enumerate(answerable_questions, start=1):

    print(f"\nQUESTION {index}: {question}")
    print("-" * 65)

    result = ask_notes(question, rag_chain)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:
        print(f"- {source['source']} | Page: {source['page']}")


print("\n" + "=" * 65)
print("EXPERIMENT 2: UNANSWERABLE QUESTIONS")
print("=" * 65)

for index, question in enumerate(unanswerable_questions, start=1):

    print(f"\nQUESTION {index}: {question}")
    print("-" * 65)

    result = ask_notes(question, rag_chain)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:
        print(f"- {source['source']} | Page: {source['page']}")


print("\n" + "=" * 65)
print("DAY 11 RAG EXPERIMENT COMPLETED!")
print("=" * 65)
