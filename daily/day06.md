
# Day 6 - Chat History and Short-Term Memory

## What I Learned
- LLMs are stateless and do not automatically remember previous calls.
- How chat applications maintain conversation history.
- How SystemMessage, HumanMessage and AIMessage work.
- Why long conversation histories consume more tokens.
- How trimming helps manage conversation history.
- How a system message defines an AI assistant's persona.

## What I Built

### 1. Memory Experiment
- Introduced myself as Rehana.
- Shared my exam date: January 4.
- Asked StudyBuddy to recall these details.
- Successfully tested memory using conversation history.

### 2. History Trimming Experiment
- Kept the system message and the last four messages.
- Removed older conversation messages.
- Tested whether StudyBuddy could still remember my name.
- Observed that StudyBuddy could no longer recall my name after the original introduction was removed.

### 3. StudyBuddy Chatbot
Created `studybuddy/chat.py` with:
- A chat(history, user_text) function.
- Conversation history management.
- A friendly StudyBuddy system persona.
- AI response storage.
- Automatic history trimming.
- An interactive terminal chat loop.

## Files Created
- `studybuddy/chat.py`
- `daily/day06.md`

## Testing Results
- Terminal chatbot executed successfully.
- StudyBuddy responded to user messages.
- Remembered my name before trimming.
- Remembered recent conversation topics after trimming.
- Could not recall my name after the original introduction was removed.

## Important Learning
LLMs are stateless. Chat applications simulate memory by sending conversation history with every request.

Trimming helps control token usage and context length, but removing older messages can cause the AI to forget important details.

## Key Takeaway
AI memory is not automatic. Conversation history must be managed and supplied by the application.
