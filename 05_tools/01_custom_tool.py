from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()

# The @tool decorator is the simplest way to turn a plain Python function into
# a LangChain tool. The function's docstring becomes the tool description that
# the model reads to decide when (and whether) to call it.

@tool
def get_weather(city: str) -> str:
    """Return the current weather for a given city."""
    # Hardcoded stub — in a real app you'd call a weather API here
    weather_data = {
        "london": "12°C, overcast",
        "new york": "22°C, sunny",
        "tokyo": "18°C, light rain",
    }
    return weather_data.get(city.lower(), f"No weather data available for '{city}'")


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b


@tool
def count_words(text: str) -> int:
    """Count the number of words in a given text string."""
    return len(text.split())


# Each tool exposes its metadata — the model uses name + description to decide
# which tool to call, and args_schema to know what arguments to pass.
print("Tool name:", get_weather.name)
print("Description:", get_weather.description)
print("Args schema:", get_weather.args)

print("\n--- Direct invocations ---")
print(get_weather.invoke({"city": "London"}))
print(add_numbers.invoke({"a": 3.5, "b": 7.2}))
print(count_words.invoke({"text": "The quick brown fox jumps over the lazy dog"}))
