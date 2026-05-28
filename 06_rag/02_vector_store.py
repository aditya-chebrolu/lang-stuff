from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings

load_dotenv()

# A vector store keeps documents together with their embedding vectors. FAISS is
# a local vector index, so it is convenient for learning and small prototypes.

documents = [
    Document(
        page_content="LangChain Expression Language composes runnables with the pipe operator.",
        metadata={"source": "lcel_notes.txt"},
    ),
    Document(
        page_content="RAG retrieves relevant chunks before asking the model to answer.",
        metadata={"source": "rag_notes.txt"},
    ),
    Document(
        page_content="Tool calling lets a model request structured function calls.",
        metadata={"source": "tools_notes.txt"},
    ),
]

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vector_store = FAISS.from_documents(documents, embeddings)

results = vector_store.similarity_search(
    "How do I answer questions using my own documents?",
    k=2,
)

for i, doc in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata["source"])
    print("Text:", doc.page_content)

