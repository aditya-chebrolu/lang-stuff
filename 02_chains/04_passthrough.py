from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough

load_dotenv()

# RunnablePassthrough lets you carry original input alongside transformed output.
# Use case: generate an answer but also keep the original question in the output dict.

llm = ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

answer_chain = (
    ChatPromptTemplate.from_messages(
        [
            ("system", "Answer the question clearly and briefly."),
            ("human", "{question}"),
        ]
    )
    | llm
    | parser
)

# RunnablePassthrough passes the input through unchanged.
# Here we run the answer chain AND pass the original question forward simultaneously.
chain = RunnableParallel(
    question=RunnablePassthrough(),
    answer=answer_chain,
)

result = chain.invoke({"question": "What is RunnablePassthrough in LangChain?"})
print(result)
print("Question:", result["question"])
print("Answer:", result["answer"])
