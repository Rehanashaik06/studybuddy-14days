# 🚀 Day 10 – Semantic Search with ChromaDB

## 🎯 Objective

Build a persistent vector database using ChromaDB and implement semantic search to retrieve relevant information from documents based on meaning.

## 🛠️ What I Built

- Integrated ChromaDB with StudyBuddy.
- Used Ollama's `nomic-embed-text` embedding model.
- Generated 768-dimensional embeddings.
- Split documents into chunks using RecursiveCharacterTextSplitter.
- Indexed 546 chunks from 129 document pages.
- Stored the vector database locally in `chroma_db/`.
- Implemented semantic search and MMR retrieval.

## 🔍 Experiment 1 – Semantic Search (K=2)

Tested five questions:

1. How are large language models trained?
2. What is the role of tokens in language models?
3. How do transformers process text?
4. What is generative artificial intelligence?
5. How can language models generate human-like responses?

## 📊 Manual Verification

Manually checked four retrieved results against their original source documents.

| Question | Verification |
|---|---|
| Q1 – LLM training | ✅ Correct |
| Q2 – Role of tokens | ✅ Correct |
| Q3 – Transformer processing | ✅ Correct |
| Q5 – Human-like responses | ✅ Correct |

**Result:** All four manually verified results were correct.

## ⚖️ Experiment 2 – K=2 vs K=6

- K=2 returned the two most relevant matching chunks.
- K=6 returned more context from additional documents and pages.
- Increasing K provided more information but also introduced some less relevant passages.

## 🔄 Experiment 3 – MMR Search (K=4)

Implemented Maximal Marginal Relevance (MMR) retrieval.

- Retrieved four chunks.
- Provided more diversity across documents and pages.
- Reduced the focus on repeatedly retrieving similar passages.

## 🧠 Key Learnings

- Semantic search retrieves information based on meaning rather than exact keyword matches.
- Embeddings convert text into numerical vectors.
- ChromaDB stores embeddings for efficient retrieval.
- Persistent storage avoids rebuilding the knowledge base every time.
- K controls the number of retrieved chunks.
- MMR improves retrieval diversity.

## 🧰 Technologies Used

- Python
- LangChain
- ChromaDB
- Ollama
- nomic-embed-text
- Sentence Transformers concepts
- Vector Search
- Semantic Search

## ✅ Day 10 Outcome

Successfully created a persistent ChromaDB knowledge base containing **546 document chunks** and completed five semantic search experiments, K-value comparison, and MMR retrieval.

**StudyBuddy is getting smarter, one day at a time! 🚀**