# Day 3 – Open and Closed Models

## What I learned
- Open-weight models: Llama, Gemma, Mistral.
- Closed models: GPT, Gemini, Claude.
- Groq provides cloud-based model access.
- Ollama allows models to run locally.
- LangChain supports multiple model providers.

## Models tested

| Feature | Groq | Ollama |
|---|---|---|
| Model | GPT-OSS 120B | Llama 3.2 |
| Type | Cloud | Local |
| Response time | 1.23 seconds | 26.98 seconds |
| API required | Yes | No |
| Internet | Required | Not required after download |

## Key observation
Groq was approximately 22 times faster than
Ollama in my test.

Ollama provides local execution and privacy,
while Groq provides faster cloud-based responses.

## Implementation
- Installed Ollama.
- Downloaded Llama 3.2.
- Installed langchain-ollama.
- Updated get_llm() to support Groq and Ollama.
- Used LLM_PROVIDER in .env to switch models.

## Conclusion
I learned how to switch between cloud and
local AI models using LangChain.