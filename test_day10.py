
from studybuddy.loaders import load_all
from studybuddy.kb import build_index, get_retriever


# =====================================================
# DAY 10 - SEMANTIC SEARCH EXPERIMENT
# =====================================================

print("\n" + "=" * 70)
print("STUDYBUDDY - DAY 10: SEMANTIC SEARCH")
print("=" * 70)


# =====================================================
# 1. LOAD DOCUMENTS AND BUILD KNOWLEDGE BASE
# =====================================================

print("\nLoading documents...")

documents = load_all("data")

print(f"Loaded {len(documents)} document pages.")

store = build_index(
    docs=documents,
    persist_directory="./chroma_db",
    collection_name="studybuddy"
)


# =====================================================
# 2. FIVE TEST QUESTIONS
# =====================================================

questions = [
    "How are large language models trained?",
    "What is the role of tokens in language models?",
    "How do transformers process text?",
    "What is generative artificial intelligence?",
    "How can language models generate human-like responses?"
]


# =====================================================
# 3. NORMAL SEMANTIC SEARCH - K=2
# =====================================================

print("\n" + "=" * 70)
print("EXPERIMENT 1: NORMAL SEARCH (K=2)")
print("=" * 70)

retriever_k2 = get_retriever(
    store,
    k=2,
    search_type="similarity"
)

for index, question in enumerate(questions, start=1):

    print(f"\nQUESTION {index}: {question}")
    print("-" * 70)

    results = retriever_k2.invoke(question)

    for result_number, doc in enumerate(results, start=1):

        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Not available")

        print(f"\nResult {result_number}")
        print(f"Source: {source}")
        print(f"Page: {page}")
        print(f"Content: {doc.page_content[:250]}")


# =====================================================
# 4. NORMAL SEMANTIC SEARCH - K=6
# =====================================================

print("\n" + "=" * 70)
print("EXPERIMENT 2: NORMAL SEARCH (K=6)")
print("=" * 70)

retriever_k6 = get_retriever(
    store,
    k=6,
    search_type="similarity"
)

question = questions[0]

print(f"\nQUESTION: {question}")
print("-" * 70)

results = retriever_k6.invoke(question)

for result_number, doc in enumerate(results, start=1):

    source = doc.metadata.get("source", "Unknown")
    page = doc.metadata.get("page", "Not available")

    print(f"\nResult {result_number}")
    print(f"Source: {source}")
    print(f"Page: {page}")
    print(f"Content: {doc.page_content[:250]}")


# =====================================================
# 5. MAXIMUM MARGINAL RELEVANCE (MMR)
# =====================================================

print("\n" + "=" * 70)
print("EXPERIMENT 3: MMR SEARCH (K=4)")
print("=" * 70)

mmr_retriever = get_retriever(
    store,
    k=4,
    search_type="mmr"
)

print(f"\nQUESTION: {question}")
print("-" * 70)

mmr_results = mmr_retriever.invoke(question)

for result_number, doc in enumerate(mmr_results, start=1):

    source = doc.metadata.get("source", "Unknown")
    page = doc.metadata.get("page", "Not available")

    print(f"\nResult {result_number}")
    print(f"Source: {source}")
    print(f"Page: {page}")
    print(f"Content: {doc.page_content[:250]}")


# =====================================================
# 6. COMPLETION
# =====================================================

print("\n" + "=" * 70)
print("DAY 10 SEMANTIC SEARCH EXPERIMENT COMPLETED!")
print("=" * 70)

print("\nExperiments completed:")
print("1. Five questions using semantic search.")
print("2. Normal search with K=2.")
print("3. Normal search with K=6.")
print("4. MMR search with K=4.")
print("\nYour StudyBuddy knowledge base is saved in chroma_db/")
