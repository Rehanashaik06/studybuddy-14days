
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

# Get the AI model
llm = get_llm()

# StudyBuddy's personality and instructions
SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly AI learning companion for beginners. "
        "Use simple language and encourage learners. "
        "Be patient and supportive. "
        "When explaining a topic, ask one check-your-understanding "
        "question at the end. "
        "Do not pretend to know information that is not present "
        "in the conversation."
    )
)

# Keep the system message and last four conversation messages
MAX_HISTORY = 4


def chat(history, user_text):
    # Start with the system message if history is empty
    if not history:
        history = [SYSTEM_MESSAGE]

    # Add the user's new message
    history.append(HumanMessage(content=user_text))

    # Send the conversation history to the LLM
    reply = llm.invoke(history)

    # Add the AI response to history
    history.append(reply)

    # Trim history but always preserve the system message
    history = [history[0]] + history[1:][-MAX_HISTORY:]

    # Return the reply and updated history
    return reply.content, history


# Run StudyBuddy as a terminal chatbot
if __name__ == "__main__":
    conversation_history = [SYSTEM_MESSAGE]

    print("StudyBuddy: Hello! I'm your learning companion.")
    print("Type 'exit' or 'quit' to end the chat.\n")

    while True:
        user_text = input("You: ").strip()

        if user_text.lower() in {"exit", "quit"}:
            print("StudyBuddy: Happy learning! See you again.")
            break

        if not user_text:
            continue

        response, conversation_history = chat(
            conversation_history,
            user_text
        )

        print("\nStudyBuddy:", response, "\n")
