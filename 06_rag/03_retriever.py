from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings

load_dotenv()

# A retriever is the standard LangChain interface for fetching relevant
# documents. Chains and agents can use retrievers without knowing which vector
# database sits underneath.

documents = [
    Document(
        page_content="Embeddings represent text as vectors for semantic search.",
        metadata={"source": "embeddings.md"},
    ),
    Document(
        page_content="Vector stores search embedded documents by similarity.",
        metadata={"source": "vector_store.md"},
    ),
    Document(
        page_content="A retriever exposes an invoke method that returns relevant documents.",
        metadata={"source": "retriever.md"},
    ),
]

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vector_store = FAISS.from_documents(documents, embeddings)

retriever = vector_store.as_retriever(search_kwargs={"k": 2})
results = retriever.invoke("What object should I use to fetch relevant chunks?")

for doc in results:
    print(f"[{doc.metadata['source']}] {doc.page_content}")

