from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

# JsonOutputParser streams the raw LLM text and parses it into a Python dict.
# No schema enforcement — the model is guided via the prompt alone.

llm = ChatOpenAI(model="gpt-4o-mini")
parser = JsonOutputParser()

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Extract information from the user's text and return it as JSON "
            "with keys: name, age, occupation. Return only valid JSON, no prose.",
        ),
        ("human", "{text}"),
    ]
)

chain = prompt | llm | parser

result = chain.invoke(
    {"text": "Hi, I'm Maria, a 34-year-old software engineer from Berlin."}
)
print(result)
print(type(result))  # dict
