from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, BaseMessage

load_dotenv()

# Manually manage conversation history as a list of messages.
# Each turn we append the human message and the AI reply, then pass the full list.

llm = ChatOpenAI(model="gpt-4o-mini")

history: list[BaseMessage] = [
    SystemMessage(content="You are a helpful assistant. Keep replies brief."),
]


def chat(user_input: str) -> str:
    history.append(HumanMessage(content=user_input))
    response = llm.invoke(history)
    history.append(AIMessage(content=response.content))
    return str(response.content)


print(
    chat(
        "My name is Aditya. im born on March 10,2000 years old and i am a software engineer."
    )
)
print(chat("What's my name?"))
print(chat("How old am I? explain how you calculated it"))


# Nice to meet you, Aditya! As of now, you're 23 years old. How can I assist you today?
# Your name is Aditya.
# You were born on March 10, 2000. As of today, October 4, 2023, you are 23 years old.

# Here's how I calculated it:
# 1. From March 10, 2000, to March 10, 2023, you turned 23 years old.
# 2. Since today is October 4, 2023, you still haven't reached your next birthday in 2024.

# So, you remain 23 years old.
