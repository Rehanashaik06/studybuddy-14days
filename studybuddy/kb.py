
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from sklearn.metrics.pairwise import cosine_similarity


# =====================================================
# 1. DOCUMENT CHUNKING
# =====================================================

def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    """Split documents into smaller searchable chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    return splitter.split_documents(docs)


# =====================================================
# 2. LOAD LOCAL OLLAMA EMBEDDINGS
# =====================================================

def get_embeddings():
    """Load local Nomic embedding model through Ollama."""

    return OllamaEmbeddings(
        model="nomic-embed-text"
    )


# =====================================================
# 3. CALCULATE COSINE SIMILARITY
# =====================================================

def calculate_similarity(sentences):
    """Generate embeddings and compare sentence pairs."""

    embeddings = get_embeddings()
    vectors = embeddings.embed_documents(sentences)

    return cosine_similarity(vectors)


# =====================================================
# 4. BUILD PERSISTENT CHROMA INDEX
# =====================================================

def build_index(
    docs,
    persist_directory="./chroma_db",
    collection_name="studybuddy"
):
    """Create or reuse a persistent Chroma knowledge base."""

    embeddings = get_embeddings()

    store = Chroma(
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory=persist_directory
    )

    existing_ids = store.get(limit=1)["ids"]

    if not existing_ids:
        print("\nKnowledge base is empty.")
        print("Creating document chunks and embeddings...")

        chunks = split_docs(docs)

        if not chunks:
            raise ValueError("No document chunks found.")

        store.add_documents(chunks)

        print(f"Successfully indexed {len(chunks)} chunks!")

    else:
        print("\nExisting knowledge base found.")
        print("Skipping indexing to prevent duplicates.")

    print(f"Stored chunks: {store._collection.count()}")

    return store


# =====================================================
# 5. GET RETRIEVER
# =====================================================

def get_retriever(store, k=4, search_type="similarity"):
    """Return a similarity or MMR retriever."""

    if search_type not in ["similarity", "mmr"]:
        raise ValueError(
            "search_type must be 'similarity' or 'mmr'."
        )

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )
