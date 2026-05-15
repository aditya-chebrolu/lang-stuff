from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage
from langchain_core.utils.function_calling import convert_to_openai_tool
from pydantic import BaseModel, Field
from typing import List

load_dotenv()

# Under the hood, .with_structured_output() uses OpenAI's tool/function-calling
# API. This file shows what that looks like one layer down: binding tools
# manually and inspecting the raw ToolCall objects the model returns.

class ExtractedEvent(BaseModel):
    """A calendar event extracted from text."""
    title: str = Field(description="Event title")
    date: str = Field(description="Event date in YYYY-MM-DD format if determinable, else natural language")
    location: str = Field(description="Location or 'unknown'")
    attendees: List[str] = Field(description="List of attendee names mentioned")

llm = ChatOpenAI(model="gpt-4o-mini")

# Convert the Pydantic schema to the OpenAI tool spec format
tool_spec = convert_to_openai_tool(ExtractedEvent)

# Bind the tool so the model knows it can call it
llm_with_tools = llm.bind_tools([tool_spec], tool_choice="ExtractedEvent")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Extract calendar event information from the user's message."),
        ("human", "{text}"),
    ]
)

chain = prompt | llm_with_tools

response = chain.invoke(
    {
        "text": (
            "Don't forget — the product review meeting with Alice and Bob is "
            "on Friday April 18th at the downtown office."
        )
    }
)

# The model returns a ToolCall rather than free text
print("Raw response type:", type(response))
print("Tool calls:", response.tool_calls)

# Extract and validate the arguments into our Pydantic model
if response.tool_calls:
    args = response.tool_calls[0]["args"]
    event = ExtractedEvent(**args)
    print("\nParsed event:")
    print(event)
    print(f"Attendees: {event.attendees}")
