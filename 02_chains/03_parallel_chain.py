from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

# RunnableParallel runs multiple chains at the same time with the same input.
# Use case: get both pros and cons of a topic in a single call.

llm = ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

pros_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "List 3 pros of the given topic. Be concise."),
        ("human", "{topic}"),
    ])
    | llm
    | parser
)

cons_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "List 3 cons of the given topic. Be concise."),
        ("human", "{topic}"),
    ])
    | llm
    | parser
)

parallel_chain = RunnableParallel(pros=pros_chain, cons=cons_chain)

result = parallel_chain.invoke({"topic": "remote work"})
print("PROS:\n", result["pros"])
print("\nCONS:\n", result["cons"])
