from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()

# Tool calling is a two-step loop:
# 1. Ask the model what tool it wants to call.
# 2. Run that tool locally and send the ToolMessage result back to the model.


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


tools = [get_weather, add_numbers]
tool_map = {tool_obj.name: tool_obj for tool_obj in tools}

llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools(tools)

messages = [HumanMessage("What is 19.5 + 23.75?")]
ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)

for tool_call in ai_message.tool_calls:
    selected_tool = tool_map[tool_call["name"]]
    tool_result = selected_tool.invoke(tool_call["args"])
    messages.append(
        ToolMessage(
            content=str(tool_result),
            tool_call_id=tool_call["id"],
        )
    )

final_response = llm_with_tools.invoke(messages)

print("Initial tool calls:", ai_message.tool_calls)
print("Final answer:", final_response.content)

