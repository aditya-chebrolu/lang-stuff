from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()

# The @tool decorator turns a normal Python function into a LangChain tool.
# The function name, type hints, and docstring become the schema the model sees.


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


@tool
def count_words(text: str) -> int:
    """Count words in a text string."""
    return len(text.split())


tools = [get_weather, add_numbers, count_words]

for tool_obj in tools:
    print("Tool name:", tool_obj.name)
    print("Description:", tool_obj.description)
    print("Args:", tool_obj.args)
    print()

print("--- Direct tool invocations ---")
print(get_weather.invoke({"city": "Tokyo"}))
print(add_numbers.invoke({"a": 12.5, "b": 7.25}))
print(count_words.invoke({"text": "LangChain tools expose typed Python functions"}))

