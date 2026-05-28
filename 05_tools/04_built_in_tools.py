from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

load_dotenv()

# LangChain community integrations expose many ready-made tools. These tools
# can be invoked directly or passed to bind_tools / agents like custom tools.

search = DuckDuckGoSearchRun()
wikipedia = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper(top_k_results=2, doc_content_chars_max=500)
)

print("DuckDuckGo tool name:", search.name)
print("DuckDuckGo description:", search.description[:160], "...")

print("\nWikipedia tool name:", wikipedia.name)
print("Wikipedia description:", wikipedia.description[:160], "...")

# Uncomment these lines when you want to make live network requests.
# print(search.invoke("latest LangChain release notes"))
# print(wikipedia.invoke("Retrieval-augmented generation"))

