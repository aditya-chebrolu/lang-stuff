from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()

# bind_tools gives the model tool schemas. It does not execute tools by itself.
# The model can respond with tool_calls when it decides a function is needed.


@tool
def get_weather(city: str) -> str:
    """Return the current weather for a supported city."""
    weather_data = {
        "london": "12C, overcast",
        "new york": "22C, sunny",
        "tokyo": "18C, light rain",
    }
    return weather_data.get(city.lower(), f"No weather data available for {city}")


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b


llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools([get_weather, add_numbers])

response = llm_with_tools.invoke("What is the weather like in Tokyo?")

print("Content:", repr(response.content))
print("Tool calls:", response.tool_calls)

if response.tool_calls:
    first_call = response.tool_calls[0]
    print("Requested tool:", first_call["name"])
    print("Arguments:", first_call["args"])

no_tool_response = llm_with_tools.invoke("What is the capital of France?")

print("\n--- No tool needed ---")
print("Content:", no_tool_response.content)
print("Tool calls:", no_tool_response.tool_calls)

