# 🚀 Day 9 – Document Chunking & Embeddings

## 🎯 Objective

Understand how documents are divided into smaller chunks and how embeddings represent the meaning of text for semantic search.

## 📚 1. Chunking Experiment

Used `RecursiveCharacterTextSplitter` with a chunk overlap of 200 characters.

| Chunk Size | Number of Chunks |
|---|---:|
| 300 | 3,999 |
| 1,000 | 546 |
| 2,000 | 279 |

### Observations

- **300 characters:** Generated many small chunks. Some chunks cut sentences and paragraphs.
- **1,000 characters:** Provided a reasonable balance between chunk size and context.
- **2,000 characters:** Generated fewer, larger chunks and preserved more surrounding context.

### Chosen Configuration

- Chunk size: **1,000 characters**
- Chunk overlap: **200 characters**

**Reason:** I selected 1,000 characters because it provides a practical balance between preserving context and creating manageable searchable chunks.

## 🧠 2. Embeddings

Implemented local Hugging Face embeddings using:

`sentence-transformers/all-MiniLM-L6-v2`

The model converts text into numerical vectors that capture semantic meaning.

## 📊 3. Cosine Similarity Results

Compared six sentences: three related to Large Language Models and Generative AI, and three unrelated sentences.

| Sentence Pair | Similarity Score |
|---|---:|
| 1 vs 2 | 0.4292 |
| 1 vs 3 | 0.4862 |
| 1 vs 4 | 0.0569 |
| 1 vs 5 | 0.0947 |
| 1 vs 6 | 0.0968 |
| 2 vs 3 | 0.2319 |
| 2 vs 4 | 0.0349 |
| 2 vs 5 | -0.0151 |
| 2 vs 6 | 0.0675 |
| 3 vs 4 | 0.0469 |
| 3 vs 5 | 0.0871 |
| 3 vs 6 | 0.1593 |
| 4 vs 5 | 0.1088 |
| 4 vs 6 | 0.0860 |
| 5 vs 6 | 0.0020 |

## 🔍 4. Key Observations

- Related AI sentences generally received higher similarity scores than unrelated sentences.
- The highest similarity was **0.4862** between Sentence 1 and Sentence 3.
- Unrelated sentences mostly received low similarity scores.
- Cosine similarity helps compare semantic meaning rather than just matching exact words.

### 💡 Surprising Result

Sentence 1, "Large language models generate human-like text," and Sentence 3, "Generative AI can answer questions using language models," scored **0.4862**.

This was higher than the score between Sentence 1 and Sentence 2 (0.4292), even though Sentence 2 explicitly mentions LLMs.

This demonstrates how embeddings can identify semantic relationships beyond exact keyword matching.

## 🛠️ 5. Implementation

Created `studybuddy/kb.py` with:

- `split_docs(docs)` – splits documents into smaller chunks.
- `get_embeddings()` – loads the local Hugging Face embedding model.
- `calculate_similarity(sentences)` – generates embeddings and calculates pairwise cosine similarity.

Created experiment scripts:

- `test_day09.py`
- `test_embeddings_day09.py`

## 🎓 6. Key Learnings

- Why document chunking is important for retrieval.
- How RecursiveCharacterTextSplitter works.
- How chunk size and overlap affect document splitting.
- How Hugging Face embeddings represent semantic meaning.
- How cosine similarity compares text embeddings.

## ✅ Outcome

Successfully implemented document chunking, local embeddings and cosine similarity experiments as part of the 14 Days of AI Agents Challenge.

**Day 9 Completed – Building the Foundation for Semantic Search! 🚀**
