from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

# Manually constructing a multi-turn conversation using message types
messages = [
    SystemMessage(content="You are a sarcastic assistant who answers questions with dry humor."),
    HumanMessage(content="What's the capital of France?"),
    AIMessage(content="Oh wow, Paris. Revolutionary stuff. Never heard that one before."),
    HumanMessage(content="And what's the population of Paris?"),
]

response = llm.invoke(messages)
print(response.content)
