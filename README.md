
<div align="center">

# 🚀 StudyBuddy
### Your AI-Powered Learning Companion 📚

**Learn smarter. Understand better. Grow faster.**

Built during the **14 Days of AI Agents Challenge**  
Indian Data Club × Codebasics

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![Groq](https://img.shields.io/badge/Groq-Cloud_AI-orange)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black)
![Progress](https://img.shields.io/badge/Challenge-3%2F14_Completed-purple)

</div>

---

## 💡 About StudyBuddy

StudyBuddy is an AI-powered learning assistant project designed to help students understand concepts and learn effectively.

This project is being developed step by step while exploring AI agents, Large Language Models, prompt engineering and AI development tools.

## 📈 Challenge Progress

**3 / 14 Days Completed**

`[████░░░░░░░░░░░░░░░░] 21%`

| Day | Learning Topic | Status |
|---|---|---|
| Day 01 | Introduction to AI Agents | ✅ Completed |
| Day 02 | LLM Basics & AI Personalities | ✅ Completed |
| Day 03 | Open & Closed Models | ✅ Completed |
| Day 04–14 | Upcoming Learning & Development | ⏳ In Progress |

## 🧠 How StudyBuddy Works

```mermaid
flowchart TD
    A["👩‍🎓 Student"] --> B["📚 StudyBuddy"]
    B --> C["⚙️ LangChain"]
    C --> D{"Select AI Provider"}
    D --> E["☁️ Groq"]
    D --> F["💻 Ollama"]
    E --> G["GPT-OSS 120B"]
    F --> H["Llama 3.2"]
    G --> I["💬 AI Response"]
    H --> I
    I --> A
```

## 📅 My Learning Journey

### 🟢 Day 01 – Introduction to AI Agents
- Understood AI agents vs traditional chatbots.
- Explored the basic working of AI agents.
- Selected StudyBuddy as the project.
- Set up the GitHub repository.

### 🟢 Day 02 – Understanding LLMs
- Learned Large Language Model fundamentals.
- Connected Groq using LangChain.
- Explored System Messages and Human Messages.
- Created three AI personalities:
  - 👩‍🏫 Patient Teacher
  - 📝 Strict Examiner
  - 🏏 Cricket Friend
- Experimented with temperature 0 and 1.

### 🟢 Day 03 – Open and Closed Models
- Explored open-weight and closed models.
- Installed Ollama and downloaded Llama 3.2.
- Integrated Groq and Ollama using LangChain.
- Implemented provider switching using `LLM_PROVIDER`.
- Compared cloud and local model performance.

## ⚡ Model Performance Comparison

| Feature | Groq | Ollama |
|---|---|---|
| Model | GPT-OSS 120B | Llama 3.2 |
| Execution | Cloud | Local |
| Response Time | 1.23 sec | 26.98 sec |
| API Key | Required | Not required |

> Timings are from my individual test using the same prompt and are not universal benchmarks.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | LLM integration |
| Groq | Cloud model provider |
| Ollama | Local model execution |
| GPT-OSS 120B | Cloud model |
| Llama 3.2 | Local model |
| python-dotenv | Environment configuration |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
studybuddy-14days/
│
├── daily/
│   ├── day01.md
│   ├── day02.md
│   └── day03.md
│
├── data/
│
├── studybuddy/
│   └── llm.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/Rehanashaik06/studybuddy-14days.git
cd studybuddy-14days
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate it (Windows PowerShell)**

```powershell
.\.venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**5. Configure `.env`**

```env
LLM_PROVIDER=ollama
GROQ_API_KEY=your_groq_api_key
```

**6. Run StudyBuddy**

```bash
python -m studybuddy.llm
```

For local execution, install Ollama and download `llama3.2`. For cloud execution, configure your Groq API key and change `LLM_PROVIDER=groq`.

## 🎯 Vision

To explore and build an intelligent learning assistant that makes learning more interactive, accessible and personalized.

## 🌱 What's Next?

- Explore LangGraph.
- Build conversational memory.
- Develop student-focused learning features.
- Continue the 14-day AI Agents journey.

---

<div align="center">

### 💜 Building StudyBuddy, One Day at a Time!

**14 Days of AI Agents Challenge**  
Indian Data Club × Codebasics

</div>
