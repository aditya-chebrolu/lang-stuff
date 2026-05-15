from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

# Chain-of-thought: instruct the model to reason step-by-step before answering
cot_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a reasoning assistant. Before giving your final answer, "
        "think through the problem step by step. Format your response as:\n"
        "Reasoning: <your step-by-step thinking>\n"
        "Answer: <final answer>",
    ),
    ("human", "{question}"),
])

chain = cot_prompt | llm | StrOutputParser()

result = chain.invoke({
    "question": "If a store sells apples for $0.50 each and oranges for $0.75 each, "
                "and I buy 4 apples and 3 oranges, how much do I spend in total?"
})
print(result)
