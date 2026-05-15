from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory

load_dotenv()

# RunnableWithMessageHistory wires history loading/saving into the chain automatically.
# MessagesPlaceholder injects the stored messages into the prompt at the right slot.

llm = ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Keep replies brief."),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
    ]
)

chain = prompt | llm | parser

# Each session_id gets its own independent history store.
store: dict[str, ChatMessageHistory] = {}

def get_session_history(session_id: str) -> ChatMessageHistory:
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

chain_with_history = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="chat_history",
)

cfg = {"configurable": {"session_id": "user-1"}}

print(chain_with_history.invoke({"input": "My favourite language is Python."}, config=cfg))
print(chain_with_history.invoke({"input": "What's my favourite language?"}, config=cfg))

# Different session — no shared memory
cfg2 = {"configurable": {"session_id": "user-2"}}
print(chain_with_history.invoke({"input": "What's my favourite language?"}, config=cfg2))
