from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.messages import HumanMessage, ToolMessage

load_dotenv()

# LangChain ships ready-made tools for common tasks. You wire them into a
# model the same way as custom @tool functions — no special treatment needed.
#
# Install extras if needed:
#   pip install duckduckgo-search wikipedia

search = DuckDuckGoSearchRun()
wiki = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=500))

tools = [search, wiki]
tools_by_name = {t.name: t for t in tools}

print("Available tools:")
for t in tools:
    print(f"  {t.name}: {t.description[:80]}...")

# --- Direct invocation (no model involved) ---
print("\n--- Direct search ---")
print(search.invoke("latest Python release"))

print("\n--- Direct Wikipedia lookup ---")
print(wiki.invoke("LangChain framework"))

# --- Bind to a model and run the full roundtrip ---
llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools(tools)

user_input = "Search the web for what LangGraph is used for."
messages = [HumanMessage(content=user_input)]

ai_msg = llm_with_tools.invoke(messages)
messages.append(ai_msg)

for call in ai_msg.tool_calls:
    result = tools_by_name[call["name"]].invoke(call["args"])
    messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))

if ai_msg.tool_calls:
    final = llm_with_tools.invoke(messages)
    print("\n--- Model answer ---")
    print(final.content)
else:
    print("\n--- Model answer (no tool used) ---")
    print(ai_msg.content)
