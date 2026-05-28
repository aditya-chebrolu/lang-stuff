from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import EmbeddingsFilter

load_dotenv()

# Contextual compression trims retrieved results before they reach the prompt.
# This example uses an embeddings-based filter: retrieve broadly, then keep only
# chunks that are semantically close enough to the question.

documents = [
    Document(
        page_content=(
            "RAG systems should retrieve source passages, include them in the "
            "prompt, and answer from those passages."
        ),
        metadata={"source": "rag_best_practices.txt"},
    ),
    Document(
        page_content=(
            "Conversation memory stores previous chat turns so future responses "
            "can refer to them."
        ),
        metadata={"source": "memory.txt"},
    ),
    Document(
        page_content=(
            "Source citations make it easier to inspect whether an answer is "
            "grounded in retrieved evidence."
        ),
        metadata={"source": "citations.txt"},
    ),
]

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vector_store = FAISS.from_documents(documents, embeddings)

base_retriever = vector_store.as_retriever(search_kwargs={"k": 3})
compressor = EmbeddingsFilter(embeddings=embeddings, similarity_threshold=0.70)

compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor,
    base_retriever=base_retriever,
)

compressed_docs = compression_retriever.invoke(
    "How can RAG answers prove they are grounded?"
)

for doc in compressed_docs:
    print(f"[{doc.metadata['source']}] {doc.page_content}")

