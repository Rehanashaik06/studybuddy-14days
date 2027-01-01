
# 🚀 Day 12 — Introduction to n8n & Visual AI Workflows

## 🎯 Today's Goal

Explore n8n, a visual workflow automation platform, and build an AI-powered workflow connecting a public API with a Large Language Model.

## 📚 What I Learned

- What n8n is and how node-based workflow automation works.
- Difference between Trigger nodes and Action nodes.
- How data flows between connected nodes.
- How JSON items carry information between nodes.
- How Expressions access values from previous nodes.
- How credentials securely connect external services.
- How LLM chains and chat models work in visual workflows.

## ⚙️ Workflow Built

Created my first StudyBuddy workflow using n8n Cloud.

### Workflow Architecture

Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain

Groq Chat Model was connected to the Basic LLM Chain as its language model.

## 🔍 Node Breakdown

### 1. Manual Trigger
Starts the workflow manually whenever execution is requested.

### 2. HTTP Request
- Method: GET
- API: Wikipedia REST API
- Retrieved the Transformer (deep learning) article.
- Successfully fetched the actual article title and summary.

### 3. Edit Fields
Extracted only the required fields:
- `title`
- `extract`

Used n8n expressions:

`{{ $json.title }}`

`{{ $json.extract.slice(0, 800) }}`

### 4. Basic LLM Chain
Processed the extracted Wikipedia content and generated exactly three beginner-friendly bullet points about Transformer architecture.

### 5. Groq Chat Model
- Connected my existing Groq account.
- Selected `openai/gpt-oss-120b`.
- Generated real LLM responses using Groq.

## 🧪 Execution Results

- Successfully executed the complete workflow.
- HTTP Request returned the real Transformer article.
- Edit Fields extracted the correct title and text.
- Groq generated exactly three relevant bullet points.
- No simulated responses were used in the successful execution.

## 🧠 Key Concepts Learned

### Triggers
Triggers determine when a workflow starts.

### Nodes
Nodes perform individual tasks such as fetching data, transforming information, or generating AI responses.

### JSON Items
Data passes between nodes as JSON items containing structured fields.

### Expressions
Expressions dynamically access and transform data from previous nodes.

### Credentials
Credentials securely store API authentication details instead of hardcoding secrets into workflow nodes.

## 🛠️ Technologies Used

- n8n Cloud
- Wikipedia REST API
- Groq API
- OpenAI GPT-OSS 120B
- JSON
- HTTP Request
- Basic LLM Chain

## 💡 Key Learning

Python allows developers to build AI chains programmatically, while n8n makes it possible to visually connect APIs, data transformations, and LLMs into automated workflows.

Both approaches are powerful, and n8n makes integrations easier to understand visually.

---

**Day 12 Completed! 🎉**

Successfully built and executed my first visual AI workflow for StudyBuddy.
