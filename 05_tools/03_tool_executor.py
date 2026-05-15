from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage

load_dotenv()

# The full tool-calling roundtrip:
#   1. User asks something
#   2. Model returns a ToolCall (no answer yet)
#   3. We run the actual tool function
#   4. We send back a ToolMessage with the result
#   5. Model now has the data it needs and writes a final answer

@tool
def get_weather(city: str) -> str:
    """Return the current weather for a given city."""
    data = {
        "london": "12°C, overcast",
        "new york": "22°C, sunny",
        "tokyo": "18°C, light rain",
    }
    return data.get(city.lower(), f"No data for '{city}'")


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b


# Build a lookup so we can dispatch by name
tools_by_name = {t.name: t for t in [get_weather, add_numbers]}

llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools(list(tools_by_name.values()))


def run_with_tools(user_input: str) -> str:
    """One-shot tool-calling loop: invoke → execute tools → final answer."""
    messages = [HumanMessage(content=user_input)]

    # Step 1: model responds — may include tool calls
    ai_msg = llm_with_tools.invoke(messages)
    messages.append(ai_msg)

    # Step 2: execute every tool the model requested
    for call in ai_msg.tool_calls:
        tool_fn = tools_by_name[call["name"]]
        result = tool_fn.invoke(call["args"])
        # ToolMessage pairs the result back to the specific call via tool_call_id
        messages.append(
            ToolMessage(content=str(result), tool_call_id=call["id"])
        )

    # Step 3: model sees the tool results and writes a final human-facing answer
    if ai_msg.tool_calls:
        final = llm_with_tools.invoke(messages)
        return final.content
    else:
        return ai_msg.content


print(run_with_tools("What's the weather in London?"))
print()
print(run_with_tools("What is 47.5 plus 88.3?"))
print()
print(run_with_tools("Who wrote Hamlet?"))  # no tool needed
