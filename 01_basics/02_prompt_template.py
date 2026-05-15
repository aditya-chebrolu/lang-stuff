from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that explains topics simply."),
        ("human", "Explain {topic} in one paragraph."),
    ]
)

chain = prompt | llm

response = chain.invoke({"topic": "vector embeddings"})
print(response.content)
