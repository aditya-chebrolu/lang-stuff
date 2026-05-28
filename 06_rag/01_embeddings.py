from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

# Embeddings turn text into numeric vectors. Similar pieces of text should land
# near each other in vector space, which is what makes semantic search possible.

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

query = "How do vector databases help with question answering?"
documents = [
    "Vector stores index embeddings so you can search by meaning.",
    "Prompt templates format variables before sending them to a model.",
    "Retrieval augmented generation adds relevant source text to a prompt.",
]

query_vector = embeddings.embed_query(query)
document_vectors = embeddings.embed_documents(documents)

print("Query vector dimensions:", len(query_vector))
print("Number of document vectors:", len(document_vectors))
print("First 5 query values:", query_vector[:5])

