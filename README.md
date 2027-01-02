# 🚀 STUDYBUDDY

### ✨ Your AI-Powered Learning Companion 📚

**Learn Smarter • Understand Better • Grow Faster**

A hands-on AI learning project built during

**14 Days of AI Agents Challenge**  
Indian Data Club × Codebasics

---

## 🌌 01 | ABOUT THE PROJECT

StudyBuddy is an AI-powered learning companion designed to help students understand complex concepts through simple explanations, personalized revision notes, flashcards, document summarisation and interactive AI conversations.

Built step by step during the 14 Days of AI Agents Challenge, the project explores:

- Artificial Intelligence and AI Agents
- Large Language Models (LLMs)
- Prompt Engineering
- LangChain and LCEL
- Cloud and Local AI Models
- Structured Output with Pydantic
- Conversational Memory and Chat History
- AI-powered Learning Workflows
- Document Loading and Summarisation
- Document Chunking and Embeddings
- Semantic Similarity and Vector Representations
- Persistent Vector Storage with ChromaDB
- Semantic Search and Maximum Marginal Relevance (MMR)
- Retrieval-Augmented Generation (RAG)
- Grounded Answers with Document Sources
- Streamlit Web Application Development
- Visual AI Workflow Automation with n8n
- Wikipedia API Integration and LLM-Powered Workflow Outputs

> 💡 **Our Goal:** Make learning smarter, simpler and more interactive with AI.

---

## 📊 02 | MY 14-DAY AI JOURNEY

### 🎯 CURRENT PROGRESS

**13 / 14 DAYS COMPLETED**

**93% — ALMOST AT THE FINISH LINE!**

| Progress | Status |
|:---|:---|
| 🟪🟪🟪🟪🟪🟪🟪🟪🟪🟪🟪🟪🟪⬜ | **93%** |
| Completed Days | **13** |
| Remaining Days | **1** |

### 🏆 LEARNING MILESTONES

| Day | Learning Milestone | Status |
|:---:|---|:---:|
| 01 | Introduction to AI Agents | ✅ Completed |
| 02 | LLM Basics & AI Personalities | ✅ Completed |
| 03 | Open & Closed Models | ✅ Completed |
| 04 | Prompt Templates & First Chain | ✅ Completed |
| 05 | Structured Output with Pydantic | ✅ Completed |
| 06 | Chat History & Short-Term Memory | ✅ Completed |
| 07 | Streamlit Web Application | ✅ Completed |
| 08 | Document Loading & Summarisation | ✅ Completed |
| 09 | Document Chunking & Embeddings | ✅ Completed |
| 10 | Persistent Vector Database & Semantic Search | ✅ Completed |
| 11 | Retrieval-Augmented Generation (RAG) | ✅ Completed |
| 12 | Introduction to n8n & Visual AI Workflows | ✅ Completed |
| 13 | Autonomous AI Agent in n8n | ✅ Completed |
| 14 | Upcoming AI Development | ⏳ In Progress |

---

## 🧠 03 | SYSTEM ARCHITECTURE

### How StudyBuddy connects to AI models

```mermaid
flowchart TD
    A["👩‍🎓 Student"] --> B["🌐 Streamlit Web App"]
    B --> C["📚 StudyBuddy"]
    C --> D["⚙️ LangChain"]
    D --> E{"AI Provider"}
    E --> F["☁️ Groq Cloud"]
    E --> G["💻 Ollama Local"]
    F --> H["GPT-OSS 120B"]
    G --> I["Llama 3.2"]
    H --> J["💡 AI Response"]
    I --> J
    J --> B
    B --> K["💬 Chat"]
    B --> L["📖 Explain"]
    B --> M["🗂️ Flashcards"]
    B --> N["📚 Summarise"]
    N --> O["📄 PDF / TXT / Web"]
    O --> P["📝 Stuff / Map-Reduce"]
    P --> J
```

### Day 04 – My First AI Workflow

```mermaid
flowchart TD
    A["📥 Student Input<br/>Topic + Learning Level"]
    A --> B["📝 Prompt Template"]
    B --> C["🤖 LLM"]
    C --> D["📖 Explanation"]
    D --> E["🔄 Second Prompt Template"]
    E --> F["🤖 LLM"]
    F --> G["📌 3 Revision Points"]
```

**Workflow:** Student Input → Explanation → Revision Points.

### Day 05 – Structured Output Workflow

```mermaid
flowchart TD
    A["📥 Student Topic"] --> B["📝 Pydantic Schema"]
    B --> C["🤖 LangChain LLM"]
    C --> D["📚 Structured Output"]
    D --> E["🗂️ 5 Flashcards"]
    D --> F["❓ 3 Quiz Questions"]
    F --> G["🎮 Interactive Terminal Quiz"]
    G --> H["🏆 Final Score"]
```

**Workflow:** Topic Input → Pydantic Schema → Structured AI Output → Flashcards & Interactive Quiz.

### Day 06 – Conversational Memory Workflow

```mermaid
flowchart TD
    A["👩‍🎓 Student Message"] --> B["💬 Chat History"]
    B --> C["📝 System Persona"]
    C --> D["✂️ History Trimming"]
    D --> E["🤖 LangChain LLM"]
    E --> F["💡 AI Response"]
    F --> G["💾 Update Conversation History"]
    G --> H["📱 Display Response"]
    G --> B
```

**Workflow:** Student Message → Conversation History → History Trimming → LLM → AI Response → Updated History.

### Day 07 – Streamlit Application Workflow

```mermaid
flowchart TD
    A["👩‍🎓 Student"] --> B["🌐 Streamlit Interface"]
    B --> C{"Choose Learning Mode"}
    C --> D["💬 Chat"]
    C --> E["📖 Explain"]
    C --> F["🗂️ Flashcards"]
    D --> G["🤖 LangChain + LLM"]
    E --> G
    F --> G
    G --> H["💡 AI-Generated Output"]
    H --> I["📱 Display in Web App"]
```

**Workflow:** Student → Streamlit Interface → Learning Mode → LangChain → AI Response → Web Application.

### Day 08 – Document Loading & Summarisation Workflow

```mermaid
flowchart TD
    A["👩‍🎓 Student"] --> B["🌐 StudyBuddy Streamlit App"]
    B --> C["📚 Summarise My Notes"]
    C --> D["📂 Document Loaders"]
    D --> E["📄 PDF"]
    D --> F["📝 TXT"]
    D --> G["🌍 Web Page"]
    E --> H["⚙️ LangChain Documents"]
    F --> H
    G --> H
    H --> I{"Summarisation Method"}
    I --> J["⚡ Stuff"]
    I --> K["🔄 Map-Reduce"]
    J --> L["📖 AI Summary"]
    K --> L
    L --> M["📱 Display in StudyBuddy"]
```

**Workflow:** Student → Document Loading → PDF / TXT / Web → Stuff or Map-Reduce → AI Summary → Streamlit Interface.

### Day 09 – Document Chunking & Embeddings Workflow

```mermaid
flowchart TD
    A["👩‍🎓 Study Documents"] --> B["📄 Loaded Documents"]
    B --> C["✂️ RecursiveCharacterTextSplitter"]
    C --> D["🧩 Text Chunks"]
    D --> E["Chunk Size: 1000<br/>Overlap: 200"]
    E --> F["🤗 Hugging Face Embeddings"]
    F --> G["🔢 Numerical Vector Representations"]
    G --> H["📐 Cosine Similarity"]
    H --> I["🔍 Semantic Relationships"]
```

**Workflow:** Documents → Recursive Chunking → Embedding Vectors → Cosine Similarity → Semantic Relationships.

### Day 10 – Persistent Vector Database & Semantic Search

```mermaid
flowchart TD
    A["📄 Documents (PDF / TXT / Web)"] --> B["📂 Document Loaders"]
    B --> C["✂️ Text Chunking"]
    C --> D["🧠 Ollama nomic-embed-text Embeddings"]
    D --> E["🗄️ ChromaDB Vector Store"]
    E --> F["🔍 Semantic Search / MMR Retriever"]
    F --> G["📚 Relevant Context"]
    G --> H["🤖 StudyBuddy AI Assistant"]
```

**Workflow:** Documents → Document Loaders → Text Chunking → Embedding Generation → ChromaDB Vector Store → Semantic Search / MMR Retriever → Relevant Context → StudyBuddy AI Assistant.

### Day 11 – Retrieval-Augmented Generation (RAG) Workflow

```mermaid
flowchart TD
    A["👩‍🎓 Student Question"] --> B["🌐 Ask My Notes Mode"]
    B --> C["🔍 ChromaDB Similarity Retriever"]
    C --> D["🧩 Relevant Document Chunks"]
    D --> E["📝 Retrieved Context + Source Metadata"]
    E --> F["🤖 LangChain RAG Prompt"]
    F --> G["⚡ Groq or Ollama LLM"]
    G --> H{"Answer Supported by Notes?"}
    H -->|"Yes"| I["💡 Grounded Answer"]
    H -->|"No"| J["I don't know from these notes."]
    I --> K["📖 Retrieved Sources with Page Numbers"]
    J --> K
    K --> L["📱 Streamlit Response"]
```

**Workflow:** Student Question → Semantic Retrieval → Relevant Document Chunks → Grounded RAG Answer or Refusal → Retrieved Sources with Page Numbers.

### Day 12 – n8n Visual AI Workflow

```mermaid
flowchart TD
    A["▶️ Manual Trigger"] --> B["🌐 HTTP Request"]
    B --> C["📰 Wikipedia REST API<br/>Transformer article"]
    C --> D["✂️ Edit Fields"]
    D --> E["📋 Extracted Title + Article Extract"]
    E --> F["🧠 Basic LLM Chain"]
    G["⚡ Groq Chat Model<br/>openai/gpt-oss-120b"] --> F
    F --> H["✅ Exactly 3 Beginner-Friendly Bullet Points"]
```

**Workflow:** Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain, with Groq Chat Model providing the LLM for the chain.

StudyBuddy now includes both Python-based AI pipelines and visual AI workflow automation using n8n.

---

### Day 13 – Autonomous AI Agent Workflow

```mermaid
flowchart TD
    A["💬 Chat Trigger"] --> B["🤖 AI Agent"]
    B --> C["⚡ Groq Chat Model<br/>openai/gpt-oss-120b"]
    B --> D["🧠 Simple Memory<br/>Context Window: 5"]
    B --> E{"Choose a Tool"}
    E --> F["🌐 Wikipedia"]
    E --> G["🧮 Calculator"]
    F --> H["📚 Background Information"]
    G --> I["🔢 Calculated Result"]
    H --> B
    I --> B
    B --> J["💡 Beginner-Friendly Response"]
```

**Workflow:** Chat Trigger → AI Agent → Groq Chat Model + Simple Memory + Tool Selection → StudyBuddy Response.

---

## 📅 04 | LEARNING TIMELINE

<details>
<summary>🟢 DAY 01 – Introduction to AI Agents</summary>

- Understood AI agents vs traditional chatbots.
- Explored the basic working of AI agents.
- Selected StudyBuddy as the project.
- Created the GitHub repository.

</details>

<details>
<summary>🟢 DAY 02 – Understanding LLMs</summary>

- Learned Large Language Model fundamentals.
- Connected Groq using LangChain.
- Explored System Messages and Human Messages.
- Created three AI personalities:
  - 👩‍🏫 Patient Teacher
  - 📝 Strict Examiner
  - 🏏 Cricket Friend
- Experimented with temperature 0 and 1.

</details>

<details>
<summary>🟢 DAY 03 – Open and Closed Models</summary>

- Explored open-weight and closed models.
- Installed Ollama and downloaded Llama 3.2.
- Integrated Groq and Ollama using LangChain.
- Implemented provider switching using `LLM_PROVIDER`.
- Compared cloud and local model performance.

</details>

<details>
<summary>🟢 DAY 04 – Prompt Templates and First Chain</summary>

- Learned reusable Prompt Templates.
- Explored LCEL pipe syntax.
- Used `StrOutputParser` to get plain-text responses.
- Built `explain_chain` for topic explanations.
- Built `study_chain` to generate three revision points.
- Used `.batch()` to process three topics.
- Understood workflows vs agents.

**Topics tested:**

1. Tokens
2. Temperature in LLMs
3. Context Window

</details>

<details>
<summary>🟢 DAY 05 – Structured Output with Pydantic</summary>

- Learned why structured output is important in AI applications.
- Explored Pydantic `BaseModel` and `Field`.
- Created a `Flashcard` model and `FlashcardSet` model.
- Generated exactly five AI-powered flashcards.
- Created a `QuizQuestion` model with four answer options.
- Used `with_structured_output()` in LangChain.
- Added validation for the correct answer index (0–3).
- Generated three quiz questions.
- Built an interactive terminal quiz.
- Implemented answer checking and score calculation.

**Testing Results:**

- Flashcards generated: 5
- Quiz questions generated: 3
- Options per question: 4
- Interactive quiz executed successfully.
- Final quiz score: 1/3.

**Key Learning:**

Pydantic validates the structure and constraints of AI-generated output, but it does not guarantee factual correctness. Generated questions and answer keys still need verification.

</details>

<details>
<summary>🟢 DAY 06 – Chat History and Short-Term Memory</summary>

- Learned that LLMs are stateless and do not automatically remember previous calls.
- Explored `SystemMessage`, `HumanMessage` and `AIMessage`.
- Understood how chat applications maintain conversation history.
- Learned why longer histories consume more tokens and context space.
- Implemented conversation history using a list of messages.
- Created a friendly StudyBuddy persona using a system message.
- Built a terminal chatbot with a continuous chat loop.
- Implemented automatic history trimming.
- Kept the system message and the latest four conversation messages.

**What I Built:**

- Created `studybuddy/chat.py`.
- Implemented `chat(history, user_text)`.
- Returned the AI response and updated conversation history.
- Added StudyBuddy's friendly learning personality.
- Added a terminal interface with `exit` and `quit` commands.

**Testing Observations:**

- StudyBuddy remembered my name before trimming.
- After trimming, it could still refer to recent conversation topics.
- Once my original introduction was removed, StudyBuddy could no longer reliably recall my name.

**Key Learning:**

LLMs do not automatically remember previous conversations. Applications simulate short-term memory by sending conversation history with every request.

Trimming helps control token usage and context length, but removing older messages can cause the AI to forget important information.

</details>

<details>
<summary>🟢 DAY 07 – Building the StudyBuddy Web Application</summary>

- Learned how to convert a Python AI project into a web application using Streamlit.
- Created the main application interface using `studybuddy/app.py`.
- Integrated existing LangChain workflows into the application.
- Designed a custom website-style interface with a dark navy and violet theme.
- Added a welcoming hero section and feature highlights.
- Implemented three learning modes:

**💬 Chat – AI Learning Companion**

- Integrated the conversational StudyBuddy chatbot.
- Used conversation history to maintain short-term context.
- Enabled interactive student–AI conversations.

**📖 Explain – Understand Any Topic**

- Integrated the explanation workflow.
- Allowed students to enter a topic and select a learning level.
- Displayed AI-generated explanations and revision points.

**🗂️ Flashcards – Smart Revision**

- Integrated structured flashcard generation.
- Generated five AI-powered flashcards.
- Displayed questions and answers for revision.

**What I Built:**

- Created `studybuddy/app.py`.
- Connected the Streamlit interface with existing AI modules.
- Used Streamlit session state for interactive application functionality.
- Customized the application using HTML and CSS.
- Added a sidebar for navigating between learning modes.
- Created a responsive, polished application experience.

**Application Features:**

| Feature | Description |
|---|---|
| Chat | Conversational AI learning assistant |
| Explain | Topic explanations and revision points |
| Flashcards | AI-generated study flashcards |
| Navigation | Sidebar-based learning mode selection |
| Interface | Custom dark-themed Streamlit UI |

**Key Learning:**

Streamlit makes it possible to transform Python-based AI workflows into interactive web applications without building a separate frontend using traditional web development frameworks.

</details>

<details>
<summary>🟢 DAY 08 – Document Loading & Summarisation</summary>

- Learned how to load different document formats using LangChain document loaders.
- Loaded PDF files using `PyPDFLoader`.
- Loaded text files using `TextLoader`.
- Loaded web pages using `WebBaseLoader`.
- Inspected document counts, content and metadata.
- Explored two document summarisation approaches: Stuff and Map-Reduce.
- Integrated summarisation into the StudyBuddy Streamlit application.

**📂 Documents Loaded:**

- `llm_introduction.pdf`
- `llm_notes.txt`
- Large Language Model Wikipedia page.

**⚡ Stuff Method**

- Combined document content into a single prompt.
- Generated a summary through one summarisation call.
- Tested the approach using the LLM Wikipedia page.

**🔄 Map-Reduce Method**

- Divided PDF content into smaller chunks.
- Generated summaries for individual chunks.
- Combined the individual summaries into a final summary.

**⏱️ Experiment Results**

| Method | Document | Time Taken |
|---|---|---:|
| Stuff | Wikipedia LLM page | 153.07 seconds |
| Map-Reduce | LLM introduction PDF | 311.38 seconds |

**💡 Comparison and Key Learning**

In this experiment, Stuff was approximately twice as fast as Map-Reduce. Stuff processes the combined content in one summarisation call, while Map-Reduce requires multiple calls to summarise and combine document chunks.

Map-Reduce is useful for larger documents that may not fit into a single model context window.

These timings are observations from my individual experiment, not universal benchmarks. The methods were tested on different documents, so the results are not a controlled performance comparison.

**🌐 What I Built:**

- Created `studybuddy/loaders.py`.
- Implemented `load_all()` to load PDF and TXT files from the data folder.
- Implemented `load_web_page()` for web content.
- Added `summarise_chain` to the existing LangChain workflows.
- Implemented Stuff and Map-Reduce summarisation.
- Added a **Summarise My Notes** mode to the Streamlit app.
- Integrated document loading and AI-generated summaries into StudyBuddy.

**Application Features After Day 08:**

| Feature | Description |
|---|---|
| Chat | Conversational AI learning assistant |
| Explain | Topic explanations and revision points |
| Flashcards | AI-generated study flashcards |
| Summarise | Summarise PDF and TXT documents using Stuff or Map-Reduce |
| Web Loading | Load web page content for summarisation |

**Key Learning:**

Document loaders make it possible to bring external information into an AI workflow. Stuff and Map-Reduce provide different approaches to summarising documents depending on their size and context requirements.

**Day 08 Outcome:** Successfully integrated document loading and AI-powered summarisation into StudyBuddy! 🚀

</details>

<details>
<summary>🟢 DAY 09 – Document Chunking & Embeddings</summary>

- Learned why documents need to be split into smaller chunks.
- Explored `RecursiveCharacterTextSplitter`.
- Experimented with chunk size and chunk overlap.
- Used local Hugging Face sentence embeddings.
- Converted text into numerical vector representations.
- Used cosine similarity to compare semantic relationships.

**Chunking Experiment**

| Chunk Size | Overlap | Number of Chunks |
|---:|---:|---:|
| 300 | 200 | 3,999 |
| 1000 | 200 | 546 |
| 2000 | 200 | 279 |

Chosen configuration: chunk size `1000` and overlap `200`, as a practical balance between manageable chunks and context preservation.

**Embedding Model**

- `sentence-transformers/all-MiniLM-L6-v2`
- Used local Hugging Face embeddings and scikit-learn cosine similarity.

**Cosine Similarity Results**

| Sentence Pair | Score |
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

Six sentences were compared: three related to AI/LLMs and three unrelated topics. All 15 unique pairs were evaluated.

**Interesting Observation**

The highest similarity was `0.4862` between:

- "Large language models generate human-like text."
- "Generative AI can answer questions using language models."

This scored higher than sentence pair 1 vs 2 (`0.4292`), demonstrating that embeddings can capture semantic relationships beyond exact keyword matching.

**What I Built**

- Created `studybuddy/kb.py`.
- Implemented `split_docs(docs)` to split documents into chunks.
- Implemented `get_embeddings()` to load the local Hugging Face embedding model.
- Implemented `calculate_similarity(sentences)` to generate embeddings and calculate pairwise cosine similarity.
- Created `test_day09.py` and `test_embeddings_day09.py` experiment scripts.
- Added `daily/day09.md`.

**Day 09 Outcome:** Successfully established the document chunking and embedding foundation for semantic search and retrieval-augmented generation! 🚀

</details>

<details>
<summary>🟢 DAY 10 – Vector Database & Semantic Search</summary>

- Integrated ChromaDB as a persistent vector database for StudyBuddy's knowledge base.
- Used Ollama's `nomic-embed-text` embedding model to generate vectors.
- Generated 768-dimensional embeddings for document chunks.
- Loaded **129 document pages** and indexed **546 document chunks**.
- Stored the persistent knowledge base in `chroma_db/`.
- Implemented similarity search and Maximal Marginal Relevance (MMR) retrieval.
- Added source file and page metadata to retrieved search results.

**Vector Database Configuration**

- Vector store: **ChromaDB**
- Embedding model: **Ollama nomic-embed-text**
- Chunk size: **1,000 characters**
- Chunk overlap: **200 characters**
- Embedding dimensions: **768**

**Semantic Search Experiments**

Five test questions were used to evaluate retrieval:

1. How are large language models trained?
2. What is the role of tokens in language models?
3. How do transformers process text?
4. What is generative artificial intelligence?
5. How can language models generate human-like responses?

Four retrieved results were manually checked against their original documents. All four verified results were marked correct.

**Retrieval Comparison**

| Search Method | Result |
|---|---|
| Similarity search with K=2 | Returns two matching chunks and the strongest direct matches. |
| Similarity search with K=6 | Returns more context, including additional passages that may be less relevant. |
| MMR search with K=4 | Returns more diverse passages from different documents and pages. |

**What I Built**

- Added persistent ChromaDB integration in `studybuddy/kb.py`.
- Built the Ollama embedding configuration for `nomic-embed-text`.
- Added similarity and MMR retriever configuration.
- Created `test_day10.py` for vector database and semantic search experiments.
- Added `daily/day10.md`.

**Key Learning**

Semantic search retrieves information based on meaning rather than exact keyword matching. ChromaDB stores embeddings persistently, allowing the knowledge base to be reused without rebuilding it for every run.

Day 9 experiments used Hugging Face embeddings, while Day 10 uses Ollama embeddings.

**Day 10 Outcome:** Successfully created a persistent vector knowledge base and implemented semantic search and MMR retrieval for StudyBuddy! 🚀

</details>

<details>
<summary>🟢 DAY 11 – Retrieval-Augmented Generation (RAG)</summary>

- Built a RAG pipeline using LangChain and ChromaDB.
- Retrieved relevant document chunks using semantic similarity search.
- Generated answers grounded only in the personal notes available in the knowledge base.
- Displayed retrieved document sources and page numbers.
- Tested 5 answerable and 2 unanswerable questions.
- All 5 answerable questions were tested successfully.
- Both unanswerable questions correctly returned:

  `I don't know from these notes.`

**What I Built**

- Created `studybuddy/rag.py`.
- Implemented `format_docs()` to include source and page metadata in retrieved context.
- Added a strict RAG prompt that allows answers only when supported by retrieved documents.
- Created `create_rag_chain()` using LangChain and LCEL.
- Implemented `initialize_rag()` to reuse or build the persistent ChromaDB knowledge base.
- Added `ask_notes()` to return the answer and deduplicated source details.
- Added the **Ask My Notes** mode to the Streamlit application.
- Added an expandable retrieved sources section with filenames, page numbers and document previews.
- Reused the existing ChromaDB knowledge base without duplicate indexing.
- Upgraded StudyBuddy to **v0.2**.

**RAG Configuration**

- Retriever: ChromaDB similarity search
- Retrieved chunks: 4
- Answer generation: LangChain RAG chain with `temperature=0`
- Context grounding: Retrieved document chunks only
- Source metadata: Filename and human-readable page number

**Testing Results**

| Question Type | Questions Tested | Successful Results |
|---|---:|---:|
| Answerable | 5 | 5 |
| Unanswerable | 2 | 2 |

**Key Learning**

RAG makes responses more reliable by retrieving relevant information before generation. A strict grounding prompt also lets the system acknowledge when the available notes do not contain enough information to answer.

**Day 11 Outcome:** Successfully integrated grounded question-answering with source citations into StudyBuddy! 🚀

</details>

<details>
<summary>🟢 DAY 12 – Introduction to n8n & Visual AI Workflows</summary>

- Explored n8n, a visual workflow automation platform.
- Created the first StudyBuddy workflow using n8n Cloud.
- Built a four-node workflow:

**Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain**

- Connected Groq Chat Model to the Basic LLM Chain.
- Used the Wikipedia REST API to retrieve the Transformer (deep learning) article.
- Used JSON expressions:

  - `{{ $json.title }}`
  - `{{ $json.extract.slice(0, 800) }}`

- Extracted the article title and content using Edit Fields.
- Integrated my existing Groq account.
- Used `openai/gpt-oss-120b` as the LLM model.
- Successfully executed the complete workflow.
- Generated exactly three beginner-friendly bullet points about Transformer architecture using real LLM output.

**What I Built**

- Created `n8n/day12-intro-workflow.json`.
- Added the workflow documentation in `daily/day12.md`.
- Connected a Manual Trigger to an HTTP Request.
- Used Edit Fields to extract the Wikipedia title and a limited article extract.
- Added a Basic LLM Chain with the Groq Chat Model.
- Prompted the model to return exactly three relevant bullet points.

**Workflow Nodes**

| Node | Purpose |
|---|---|
| Manual Trigger | Starts the workflow manually |
| HTTP Request | Retrieves the Transformer article summary from Wikipedia |
| Edit Fields | Extracts the title and first 800 characters of the article extract |
| Basic LLM Chain | Sends the article content to the Groq language model |
| Groq Chat Model | Provides `openai/gpt-oss-120b` for the LLM chain |

**Key Learning**

Python-based AI pipelines in StudyBuddy are implemented programmatically, while n8n provides a visual way to connect APIs, transform JSON data and integrate LLMs. Both approaches can be combined to build more flexible AI workflows.

**Day 12 Outcome:** Successfully built and executed a visual AI workflow in n8n Cloud for StudyBuddy! 🚀

</details>

<details>
<summary>🟢 DAY 13 – Autonomous AI Agent in n8n</summary>

- Built **StudyBuddy v0.3 – Autonomous AI Agent** in n8n.
- Connected a Chat Trigger to an AI Agent.
- Added the Groq Chat Model using `openai/gpt-oss-120b`.
- Added Simple Memory with a context window length of 5.
- Connected Wikipedia and Calculator tools to the AI Agent.
- Created a custom StudyBuddy system message for beginner-friendly explanations.
- Tested four messages in one conversation session.

**What I Built**

- Created `n8n/day13-studybuddy-agent.json`.
- Added the workflow documentation in `daily/day13.md`.
- Configured the Chat Trigger as the entry point.
- Configured the AI Agent to choose tools dynamically.
- Added memory and tool sub-nodes to the agent.

**Verified Agent Behaviour**

| Test | Verified Result |
|---|---|
| Attention mechanisms | The agent recalled "attention mechanisms" during the later memory check |
| 512 × 512 | The Calculator returned 262,144 |
| Transformer paper | The answer was answered correctly; Wikipedia returned an unrelated page |
| Memory recall | Simple Memory recalled the topic "attention mechanisms" |

- Executed four messages in the same conversation session.
- Inspector execution logs showed the agent's tool calls and memory behaviour.
- The Calculator successfully returned 262,144 for 512 × 512.
- Simple Memory successfully recalled the topic "attention mechanisms".

**Improvement Areas**

- For the Transformer paper question, Wikipedia selected an unrelated page instead of the expected Transformer paper. Retrieval quality needs improvement.
- One response exceeded the 150-word limit specified in the system message.

**Key Learning**

The difference between a fixed **Basic LLM Chain** and an autonomous **AI Agent** is control. A Basic LLM Chain follows a fixed workflow with a single prompt and model call, while an AI Agent can inspect the user's request, choose an attached tool when needed, use memory and decide the next step at runtime.

**Day 13 Outcome:** Successfully built and tested StudyBuddy v0.3 as an autonomous AI Agent with memory and tool use in n8n! 🚀

</details>

---

## 🌟 05 | APPLICATION PREVIEW

### Meet the StudyBuddy Web Application

Your AI-powered learning companion, now with an interactive web interface!

<div align="center">

<img src="assets/Screenshot%202026-12-27%20200556.png" width="100%" alt="StudyBuddy Dashboard"/>

*StudyBuddy – Day 07 Application Interface*

</div>

### Core Learning Modes

| Mode | What It Does |
|---|---|
| 💬 Chat | Interact with your AI learning companion. |
| 📖 Explain | Understand topics through AI-generated explanations. |
| 🗂️ Flashcards | Generate five structured flashcards for revision. |
| 📚 Summarise | Load and summarise PDF and TXT study documents. |
| 🔍 Semantic Search | Retrieve relevant study passages using meaning-based search. |
| 🔎 Ask My Notes | Answer questions from personal notes using RAG and display source references. |
| 🔄 Visual AI Workflows | Automate API retrieval and LLM generation through n8n nodes and Groq. |

---

## ⚡ 06 | MODEL PERFORMANCE LAB

A small experiment comparing cloud and local model execution.

| Feature | Groq | Ollama |
|---|---|---|
| Model | GPT-OSS 120B | Llama 3.2 |
| Execution | Cloud | Local |
| Response Time | 1.23 sec | 26.98 sec |
| API Key | Required | Not required |

> Timings are from my individual test using the same prompt. They are not universal benchmarks.

---

## 🔗 07 | TECHNOLOGY STACK

<div align="center">

| Technology | Role in StudyBuddy |
|---|---|
| 🐍 Python | Core programming language |
| 🦜 LangChain | LLM integration and workflows |
| ⚡ Groq | Cloud model provider |
| 🦙 Ollama | Local model execution |
| 🧠 GPT-OSS 120B | Cloud model |
| 💻 Llama 3.2 | Local model |
| 🔐 python-dotenv | Environment configuration |
| 📦 Pydantic | Structured output and validation |
| 💬 LangChain Messages | Conversation history management |
| 📄 PyPDF | PDF document loading |
| 🌐 BeautifulSoup | Web page parsing support |
| 📚 LangChain Community | PDF, text and web document loaders |
| ✂️ LangChain Text Splitters | Recursive document chunking |
| 🤗 Hugging Face Embeddings | Local sentence vector generation |
| 🤗 Hugging Face Sentence Transformers | `sentence-transformers/all-MiniLM-L6-v2` embedding experiments |
| 🧮 scikit-learn | Cosine similarity calculations |
| 🗄️ ChromaDB | Persistent vector database and semantic retrieval |
| 🧩 nomic-embed-text | Ollama embedding model for 768-dimensional vectors |
| 🔎 Retrieval-Augmented Generation | Grounded answer generation using retrieved document context |
| 🧩 RunnableParallel / LCEL | RAG retrieval and answer generation workflows |
| 📄 PyPDFLoader | PDF document loading |
| 📝 TextLoader | Text document loading |
| 🌍 WebBaseLoader | Web page document loading |
| ✂️ RecursiveCharacterTextSplitter | Chunking documents with configurable size and overlap |
| 🎈 Streamlit | Interactive web application |
| 🎨 HTML & CSS | Custom application styling |
| 🔄 n8n | Visual workflow automation platform |
| 🌐 Wikipedia REST API | Retrieved the Transformer (deep learning) article |
| 🔗 Groq Chat Model Node | Connected `openai/gpt-oss-120b` to n8n Basic LLM Chain |
| 🛠️ Git & GitHub | Version control |

</div>

---

## 📁 08 | PROJECT STRUCTURE

```text
studybuddy-14days/
│
├── assets/
│   └── Screenshot 2026-12-27 200556.png
│
├── daily/
│   ├── day01.md
│   ├── day02.md
│   ├── day03.md
│   ├── day04.md
│   ├── day05.md
│   ├── day06.md
│   ├── day07.md
│   ├── day08.md
│   ├── day09.md
│   ├── day10.md
│   ├── day11.md
│   ├── day12.md
│   └── day13.md
│
├── data/
│   ├── llm_introduction.pdf
│   ├── llm_notes.txt
│   ├── large-language-model.pdf
│   ├── transformer.pdf
│   └── generative-ai.pdf
│
├── studybuddy/
│   ├── __init__.py
│   ├── app.py
│   ├── llm.py
│   ├── chains.py
│   ├── schemas.py
│   ├── chat.py
│   ├── loaders.py
│   ├── kb.py
│   └── rag.py
│
├── n8n/
│   ├── day12-intro-workflow.json
│   └── day13-studybuddy-agent.json
│
├── .env.example
├── .gitignore
├── requirements.txt
├── test_day08.py
├── test_summarise_day08.py
├── test_day09.py
├── test_embeddings_day09.py
├── test_day10.py
├── test_day11.py
├── chroma_db/
└── README.md
```

---

## ⚙️ 09 | GETTING STARTED

### 1. Clone the repository

```bash
git clone https://github.com/Rehanashaik06/studybuddy-14days.git
cd studybuddy-14days
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the root directory:

```env
LLM_PROVIDER=ollama
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

### 6. Run the StudyBuddy Web Application

From the project root directory, run:

```bash
python -m streamlit run studybuddy/app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

### 7. Run Individual Modules (Optional)

To test the AI model:

```bash
python -m studybuddy.llm
```

To test AI workflows:

```bash
python -m studybuddy.chains
```

To start the terminal chatbot:

```bash
python -m studybuddy.chat
```

For local execution, install Ollama and download `llama3.2`. For cloud execution, configure your Groq API key and set `LLM_PROVIDER=groq`.

---

## 🏅 10 | KEY ACHIEVEMENTS & LEARNING JOURNEY

- **Day 7:** Built an interactive AI application with chat, topic explanations, flashcard generation, session state and a custom Streamlit interface.
- **Day 8:** Added PDF, TXT and web document loading plus Stuff and Map-Reduce summarisation.
- **Day 9:** Implemented document chunking, Hugging Face embeddings and cosine similarity experiments.
- **Day 10:** Added a persistent ChromaDB vector database and meaning-based semantic retrieval with Ollama embeddings and MMR.
- **Day 11:** Built a LangChain and ChromaDB RAG pipeline that answers from personal notes, refuses unsupported questions and displays document sources and page numbers.
- **Day 12:** Built and successfully executed a visual AI workflow in n8n that retrieves the Transformer article from Wikipedia, extracts key fields and generates exactly three beginner-friendly bullet points through Groq's `openai/gpt-oss-120b` model.
- **Day 13:** Built StudyBuddy v0.3 as an autonomous n8n AI Agent with Groq's `openai/gpt-oss-120b`, Simple Memory, Wikipedia and Calculator tools, and verified calculator, memory and execution-log behaviour.

StudyBuddy has evolved from a terminal-based AI chatbot into a document-aware learning companion that can explain concepts, maintain conversations, generate revision materials, summarise documents, retrieve relevant knowledge and answer grounded questions from personal notes. It now includes both Python-based AI pipelines and visual AI workflow automation using n8n, including an autonomous agent that can choose tools and use memory. The application is now **StudyBuddy v0.3**.

---

## 🔮 11 | WHAT'S NEXT?

- [ ] Explore LangGraph and AI agent workflows.
- [ ] Explore persistent memory across separate sessions.
- [ ] Develop more student-focused learning features.
- [x] Explore tool calling and agent capabilities.
- [ ] Continue building StudyBuddy throughout the challenge.

---

## 🌱 12 | THE VISION

To transform StudyBuddy into an intelligent learning companion that helps students:

- Understand difficult concepts.
- Generate personalized study notes.
- Revise important topics.
- Learn through interactive AI experiences.
- Practice concepts using AI-generated flashcards and quizzes.
- Summarise information from different document sources.
- Continue conversations with short-term conversational memory.
- Split and embed documents for semantic understanding.
- Search study material using meaning rather than only exact keywords.
- Build retrieval-augmented generation workflows grounded in trusted documents.
- Connect APIs, data transformations and LLMs through visual AI workflows.

---

<div align="center">

# 💜 BUILDING STUDYBUDDY, ONE DAY AT A TIME!

**14 Days of AI Agents Challenge**

Indian Data Club × Codebasics

⭐ If you find this project interesting, feel free to explore the repository!

</div>