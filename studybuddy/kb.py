
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. SPLIT DOCUMENTS INTO CHUNKS
# ==========================================

def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    """Split documents into smaller searchable chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(docs)

    return chunks


# ==========================================
# 2. LOAD LOCAL HUGGING FACE EMBEDDINGS
# ==========================================

def get_embeddings():
    """Load a free local sentence embedding model."""

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return embeddings


# ==========================================
# 3. CALCULATE COSINE SIMILARITY
# ==========================================

def calculate_similarity(sentences):
    """Generate embeddings and compare every sentence pair."""

    embeddings = get_embeddings()

    vectors = embeddings.embed_documents(sentences)

    scores = cosine_similarity(vectors)

    return scores


# ==========================================
# 4. QUICK TEST
# ==========================================

if __name__ == "__main__":

    sentences = [
        "Large language models generate human-like text.",
        "LLMs are trained on large amounts of text data.",
        "Generative AI can answer questions using language models.",
        "Cricket is a popular sport played with a bat and ball.",
        "The Earth revolves around the Sun.",
        "Cooking requires ingredients and different techniques."
    ]

    similarity_scores = calculate_similarity(sentences)

    print("\nDAY 9 - COSINE SIMILARITY RESULTS\n")

    for i in range(len(sentences)):
        for j in range(i + 1, len(sentences)):
            print(
                f"Sentence {i + 1} vs Sentence {j + 1}: "
                f"{similarity_scores[i][j]:.4f}"
            )
