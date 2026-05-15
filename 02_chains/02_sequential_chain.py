from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Sequential chain: chain A's output feeds into chain B's input.
# Use case: generate a blog title, then write the intro based on that title.

llm = ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

title_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a creative blog title generator."),
        ("human", "Generate a catchy blog title about: {topic}"),
    ]
)

intro_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a blog writer."),
        ("human", "Write a 2-sentence intro paragraph for a blog post titled: {title}"),
    ]
)

# Chain 1: topic → title
title_chain = title_prompt | llm | parser

# Chain 2: title → intro
# The output of title_chain is a string; we pass it as {"title": ...} to intro_prompt
intro_chain = intro_prompt | llm | parser

# Connect them: the output of title_chain becomes the input key "title" for intro_chain
full_chain = title_chain | (lambda title: {"title": title}) | intro_chain

result = full_chain.invoke({"topic": "the future of AI agents"})
print(result)
