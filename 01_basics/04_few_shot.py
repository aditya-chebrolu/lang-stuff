from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

# Examples to teach the model a pattern
examples = [
    {"input": "happy", "output": "sad xx"},
    {"input": "tall", "output": "short xx"},
    {"input": "fast", "output": "slow xx"},
]

example_prompt = ChatPromptTemplate.from_messages(
    [
        ("human", "{input}"),
        ("ai", "{output}"),
    ]
)

few_shot_prompt = FewShotChatMessagePromptTemplate(
    example_prompt=example_prompt,
    examples=examples,
)

print(few_shot_prompt.format(input="bright"))

final_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You give the opposite of the word the user provides."),
        few_shot_prompt,
        ("human", "{input}"),
    ]
)

chain = final_prompt | llm

response = chain.invoke({"input": "bright"})
print(response.content)
