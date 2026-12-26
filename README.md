 <div align="center">

# 🚀 STUDYBUDDY
### ✨ Your AI-Powered Learning Companion 📚

**Learn Smarter • Understand Better • Grow Faster**

A hands-on AI learning project built during

**14 Days of AI Agents Challenge**  
Indian Data Club × Codebasics

<br/>

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-Cloud_AI-orange?style=for-the-badge)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black?style=for-the-badge)
![Progress](https://img.shields.io/badge/Challenge-6%2F14-purple?style=for-the-badge)

</div>

---

## 🌌 01 | ABOUT THE PROJECT

StudyBuddy is an AI-powered learning companion designed to help students understand complex concepts through simple explanations and personalized revision notes.

The project is being built step by step while exploring:

- Artificial Intelligence and AI Agents
- Large Language Models (LLMs)
- Prompt Engineering
- LangChain and LCEL
- Cloud and Local AI Models
- Structured Output with Pydantic
- Conversational Memory and Chat History
- AI-powered Learning Workflows

> 💡 **Our Goal:** Make learning smarter, simpler and more interactive with AI.

---

## 📊 02 | MY 14-DAY AI JOURNEY

<div align="center">

### CURRENT PROGRESS

# 06 / 14 DAYS

![Progress](https://img.shields.io/badge/Progress-43%25-purple?style=for-the-badge)

`█████████░░░░░░░░░░░` **43% Completed**

</div>

| Day | Learning Milestone | Status |
|:---:|---|:---:|
| 01 | Introduction to AI Agents | ✅ |
| 02 | LLM Basics & AI Personalities | ✅ |
| 03 | Open & Closed Models | ✅ |
| 04 | Prompt Templates & First Chain | ✅ |
| 05 | Structured Output with Pydantic | ✅ |
| 06 | Chat History & Short-Term Memory | ✅ |
| 07–14 | Upcoming AI Development | ⏳ |

---

## 🧠 03 | SYSTEM ARCHITECTURE

### How StudyBuddy connects to AI models

```mermaid
flowchart TD
    A["👩‍🎓 Student"] --> B["📚 StudyBuddy"]
    B --> C["⚙️ LangChain"]
    C --> D{"AI Provider"}
    D --> E["☁️ Groq Cloud"]
    D --> F["💻 Ollama Local"]
    E --> G["GPT-OSS 120B"]
    F --> H["Llama 3.2"]
    G --> I["💬 AI Response"]
    H --> I
    I --> A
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

    style A fill:#dbeafe,stroke:#2563eb,color:#111827
    style C fill:#ede9fe,stroke:#7c3aed,color:#111827
    style F fill:#ede9fe,stroke:#7c3aed,color:#111827
    style G fill:#dcfce7,stroke:#16a34a,color:#111827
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

---

## ⚡ 05 | MODEL PERFORMANCE LAB

A small experiment comparing cloud and local model execution.

| Feature | Groq | Ollama |
|---|---|---|
| Model | GPT-OSS 120B | Llama 3.2 |
| Execution | Cloud | Local |
| Response Time | 1.23 sec | 26.98 sec |
| API Key | Required | Not required |

> Timings are from my individual test using the same prompt. They are not universal benchmarks.

---

## 🔗 06 | TECHNOLOGY STACK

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
| 🛠️ Git & GitHub | Version control |

</div>

---

## 📁 07 | PROJECT STRUCTURE

```text
studybuddy-14days/
│
├── daily/
│   ├── day01.md
│   ├── day02.md
│   ├── day03.md
│   ├── day04.md
│   ├── day05.md
│   └── day06.md
│
├── data/
│
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py
│   ├── chains.py
│   ├── schemas.py
│   └── chat.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ 08 | GETTING STARTED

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

### 6. Run StudyBuddy

To test the AI model:

```bash
python -m studybuddy.llm
```

To test the AI workflows, flashcards and interactive quiz:

```bash
python -m studybuddy.chains
```

To start the conversational StudyBuddy chatbot:

```bash
python -m studybuddy.chat
```

For local execution, install Ollama and download `llama3.2`. For cloud execution, configure your Groq API key and set `LLM_PROVIDER=groq`.

---

## 🔮 09 | WHAT'S NEXT?

- [ ] Explore LangGraph and AI agent workflows.
- [ ] Explore persistent memory across separate sessions.
- [ ] Develop more student-focused learning features.
- [ ] Explore tool calling and agent capabilities.
- [ ] Continue building StudyBuddy throughout the challenge.

---

## 🌱 10 | THE VISION

To transform StudyBuddy into an intelligent learning companion that helps students:

- Understand difficult concepts.
- Generate personalized study notes.
- Revise important topics.
- Learn through interactive AI experiences.
- Practice concepts using AI-generated flashcards and quizzes.
- Continue conversations with short-term conversational memory.

---

<div align="center">

# 💜 BUILDING STUDYBUDDY, ONE DAY AT A TIME!

**14 Days of AI Agents Challenge**

Indian Data Club × Codebasics

⭐ If you find this project interesting, feel free to explore the repository!

</div>