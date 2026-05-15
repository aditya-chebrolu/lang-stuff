from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# LCEL (LangChain Expression Language) uses the | pipe operator to compose chains.
# Each component's output becomes the next component's input.
# prompt → llm → parser is the standard pattern.

llm = ChatOpenAI(model="gpt-4o-mini")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}"),
])

# The | operator builds a Runnable chain
chain = prompt | llm | StrOutputParser()

result = chain.invoke({"input": "Give me a one-sentence definition of LCEL."})
print(result)
