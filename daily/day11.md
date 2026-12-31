
# 🚀 Day 11 — Retrieval-Augmented Generation (RAG)

## 🎯 Today's Goal

Build a RAG-based question-answering system that answers questions using the documents stored in StudyBuddy's knowledge base.

## 📚 What I Learned

- Difference between closed-book and open-book question answering.
- How Retrieval-Augmented Generation works.
- How to retrieve relevant document chunks using semantic search.
- How to provide grounded answers using retrieved context.
- How to display document sources and page numbers.
- How to handle questions that are not answered by the available notes.

## ⚙️ Implementation

Created `studybuddy/rag.py` with:

- `format_docs()` — formats retrieved document chunks with source information.
- `rag_prompt` — instructs the LLM to answer only from retrieved context.
- `create_rag_chain()` — connects retrieval and generation.
- `initialize_rag()` — loads documents and initializes the knowledge base.
- `ask_notes()` — returns answers and retrieved source details.

## 🧪 Experiments

Tested the RAG system with:

- 5 answerable questions.
- 2 unanswerable questions.

### Results

- Answerable questions: 5/5 tested successfully.
- Unanswerable questions: 2/2 correctly returned:

  `I don't know from these notes.`

- Retrieved document sources and page information were displayed.
- Existing ChromaDB knowledge base was reused without duplicate indexing.

## 🖥️ StudyBuddy Integration

Added **Ask My Notes** mode to the Streamlit application.

Users can now:
1. Enter a question about their documents.
2. Receive an answer grounded in retrieved context.
3. Expand the Retrieved Sources section.
4. View source filenames, page numbers, and retrieved text.

Updated the application version to **StudyBuddy v0.2**.

## 🛠️ Technologies Used

- Python
- LangChain
- ChromaDB
- Ollama Embeddings
- Groq LLM
- Streamlit
- Retrieval-Augmented Generation (RAG)

## 💡 Key Learning

RAG helps make AI responses more reliable by retrieving relevant information from a knowledge base before generating an answer. It also helps the system acknowledge when the available notes do not contain the answer.

---

**Day 11 Completed! 🎉**

StudyBuddy can now answer questions from personal notes with retrieved source information.
