from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

# PydanticOutputParser injects format instructions into the prompt and
# validates the LLM's JSON response against a Pydantic model.

class Person(BaseModel):
    name: str = Field(description="Full name of the person")
    age: int = Field(description="Age in years")
    occupation: str = Field(description="Job title or profession")
    city: str = Field(description="City of residence")

llm = ChatOpenAI(model="gpt-4o-mini")
parser = PydanticOutputParser(pydantic_object=Person)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Extract structured information from the user's text.\n"
            "{format_instructions}",
        ),
        ("human", "{text}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

chain = prompt | llm | parser

result = chain.invoke(
    {"text": "Hi, I'm Maria, a 34-year-old software engineer living in Berlin."}
)
print(result)            # Person(name='Maria', age=34, ...)
print(result.name)       # attribute access — it's a real Pydantic object
print(type(result))
