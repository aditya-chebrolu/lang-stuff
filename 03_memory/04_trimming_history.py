from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import trim_messages, SystemMessage, HumanMessage, AIMessage
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

# trim_messages keeps the history within a token budget so the context window
# doesn't overflow in long conversations.

llm = ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

trimmer = trim_messages(
    max_tokens=300,
    strategy="last",          # keep the most recent messages
    token_counter=llm,        # use the model's tokeniser for accurate counts
    include_system=True,      # always keep the system message
    allow_partial=False,
    start_on="human",         # trimmed window must start with a human turn
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Keep replies brief."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}"),
    ]
)

# Trim the history before it reaches the prompt
chain = (
    RunnablePassthrough.assign(history=lambda x: trimmer.invoke(x["history"]))
    | prompt
    | llm
    | parser
)

# Simulate a long conversation history
history = [
    SystemMessage(content="You are a helpful assistant. Keep replies brief."),
    HumanMessage(content="Tell me about black holes."),
    AIMessage(content="Black holes are regions where gravity is so strong that nothing escapes."),
    HumanMessage(content="How are they formed?"),
    AIMessage(content="They form when massive stars collapse at the end of their lives."),
    HumanMessage(content="What is the event horizon?"),
    AIMessage(content="The event horizon is the boundary beyond which escape is impossible."),
    HumanMessage(content="Can anything escape a black hole?"),
    AIMessage(content="Hawking radiation allows very slow energy loss, but practically nothing escapes."),
]

result = chain.invoke({"input": "Summarise what we discussed.", "history": history})
print(result)
