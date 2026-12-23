import os
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature=0.3):
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=temperature
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2",
            temperature=temperature
        )

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")


if __name__ == "__main__":
    llm = get_llm()

    prompt = "What is generative AI? Explain in simple words."

    start_time = time.time()
    response = llm.invoke(prompt)
    end_time = time.time()

    print("\nStudyBuddy Response:")
    print(response.content)

    print(f"\nResponse time: {end_time - start_time:.2f} seconds")