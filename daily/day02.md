
# Day 2 – Set Up and Make My First LLM Call

## What I learned

1. Virtual environments keep project packages separate.
2. LangChain provides a common interface to interact with language models.
3. An LLM API allows Python applications to communicate with AI models.
4. API keys must be stored securely in a .env file.
5. System messages define the AI's role and behaviour.
6. Temperature controls randomness and variation in responses.
7. Max tokens controls the maximum number of tokens generated.

## Setup

- Created a Python virtual environment using venv.
- Installed langchain, langchain-groq and python-dotenv.
- Created a Groq API key.
- Stored the key in .env.
- Connected Python to Groq using LangChain.
- Successfully received my first LLM response.

## Experiment 1 – Three System Messages

Question: Explain what an LLM is in 3 short lines.

### Patient Teacher
Received a simple, beginner-friendly explanation.

### Strict Examiner
Received a formal explanation using technical terms such as neural network and statistical patterns.

### Cricket Friend
Received an explanation using cricket examples such as a veteran batsman, match reports and cover drive.

Funniest response: The cricket friend, especially the comparison with a well-timed cover drive.

## Experiment 2 – Temperature

Question: Explain what an LLM is using a funny cricket example in 3 lines.

### Temperature 0
The response compared an LLM to a super-savvy cricket coach and explained next-word prediction using a batsman's prediction of the ball.

### Temperature 1
The response used more imaginative language, including the phrase "a river of text, not a grassy field".

### Observation
Temperature 0 produced a more straightforward explanation, while temperature 1 produced more expressive wording.

## Key Takeaway

I learned how to connect Python to an LLM using LangChain and Groq. I also understood how system messages and temperature influence AI responses.

## Project Progress

Created studybuddy/llm.py with a get_llm() function to reuse the chat model in StudyBuddy.
