
from operator import itemgetter

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableLambda,
    RunnablePassthrough,
    RunnableParallel,
)

from studybuddy.llm import get_llm
from studybuddy.kb import build_index, get_retriever
from studybuddy.loaders import load_all


# =====================================================
# FORMAT RETRIEVED DOCUMENTS
# =====================================================

def format_docs(docs):
    formatted_chunks = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page")

        if page is not None:
            page = int(page) + 1
        else:
            page = "Not available"

        formatted_chunks.append(
            f"[Source: {source} | Page: {page}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted_chunks)


# =====================================================
# RAG PROMPT
# =====================================================

rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are StudyBuddy, an AI learning assistant.

Your task is to answer the user's question using ONLY
the information available in the retrieved context.

FOLLOW THESE RULES STRICTLY:

1. Use only the retrieved context. Never use outside knowledge.

2. First decide whether the context contains enough
   information to answer the question.

3. If the answer is NOT clearly supported by the context,
   respond with exactly this sentence:

   I don't know from these notes.

4. If the answer IS supported by the context:
   - Give a clear and simple answer.
   - Include the source filename and page number.
   - Use only source information shown in the context.

5. NEVER provide an answer and then say
   "I don't know from these notes."

6. NEVER invent a source or page number.

7. Do not add unrelated information.

8. Return either:
   A. A supported answer with its source and page.
   OR
   B. The exact refusal sentence.

Retrieved Context:

{context}
"""
    ),
    ("human", "{question}")
])


# =====================================================
# CREATE RAG CHAIN
# =====================================================

def create_rag_chain(store):

    retriever = get_retriever(
        store,
        k=4,
        search_type="similarity"
    )

    retrieval_chain = RunnableParallel({
        "question": RunnablePassthrough(),
        "source_documents": retriever
    })

    answer_chain = (
        RunnablePassthrough.assign(
            context=RunnableLambda(
                lambda data: format_docs(data["source_documents"])
            )
        )
        | rag_prompt
        | get_llm(temperature=0)
        | StrOutputParser()
    )

    rag_chain = RunnableParallel({
        "answer": answer_chain,
        "source_documents": itemgetter("source_documents")
    })

    complete_chain = retrieval_chain | rag_chain

    return complete_chain, retriever


# =====================================================
# INITIALIZE RAG
# =====================================================

def initialize_rag():

    documents = load_all("data")

    if not documents:
        raise ValueError(
            "No documents found in the data folder."
        )

    store = build_index(
        documents,
        persist_directory="./chroma_db",
        collection_name="studybuddy"
    )

    rag_chain, retriever = create_rag_chain(store)

    return rag_chain, retriever


# =====================================================
# ASK QUESTIONS FROM NOTES
# =====================================================

def ask_notes(question, rag_chain):

    if not question or not question.strip():
        raise ValueError("Please enter a question.")

    result = rag_chain.invoke(question.strip())

    sources = []
    seen_sources = set()

    for doc in result["source_documents"]:

        source = doc.metadata.get(
            "source",
            "Unknown source"
        )

        page = doc.metadata.get("page")

        if page is not None:
            page = int(page) + 1
        else:
            page = "Not available"

        # Remove duplicate source-page combinations
        source_key = (source, page)

        if source_key in seen_sources:
            continue

        seen_sources.add(source_key)

        sources.append({
            "source": source,
            "page": page,
            "content": doc.page_content
        })

    return {
        "answer": result["answer"],
        "sources": sources
    }
