from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

load_dotenv()

# When you bind tools to a model, you're not running the tools yet — you're
# giving the model the schema so it can decide to emit a ToolCall in its
# response instead of free text. This file shows what those raw ToolCall
# objects look like before you do anything with them.

@tool
def get_weather(city: str) -> str:
    """Return the current weather for a given city."""
    weather_data = {
        "london": "12°C, overcast",
        "new york": "22°C, sunny",
        "tokyo": "18°C, light rain",
    }
    return weather_data.get(city.lower(), f"No data for '{city}'")


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b


llm = ChatOpenAI(model="gpt-4o-mini")

# bind_tools tells the model about available tools without executing them
llm_with_tools = llm.bind_tools([get_weather, add_numbers])

# --- Example 1: model decides to call a tool ---
response = llm_with_tools.invoke("What's the weather like in Tokyo right now?")

print("Content (empty when tool call is chosen):", repr(response.content))
print("Tool calls:", response.tool_calls)

if response.tool_calls:
    call = response.tool_calls[0]
    print(f"\nTool: {call['name']}")
    print(f"Args: {call['args']}")

# --- Example 2: model calls no tool (no tool needed) ---
response2 = llm_with_tools.invoke("What is the capital of France?")
print("\n--- No tool needed ---")
print("Content:", response2.content)
print("Tool calls:", response2.tool_calls)
