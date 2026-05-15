from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_message_histories import ChatMessageHistory

load_dotenv()

# ConversationBufferMemory pattern using ChatMessageHistory.
# The buffer stores every message; nothing is dropped.

llm = ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Keep replies brief."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}"),
    ]
)

chain = prompt | llm | parser

buffer = ChatMessageHistory()


def chat(user_input: str) -> str:
    response = chain.invoke({"input": user_input, "history": buffer.messages})
    buffer.add_user_message(user_input)
    buffer.add_ai_message(response)
    return response


print(chat("I'm learning LangChain."))
print(chat("What did I just tell you?"))
print(chat("Give me one tip for it."))
