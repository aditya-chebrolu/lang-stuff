from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

load_dotenv()

# Full RAG flow:
# 1. Retrieve documents related to the question.
# 2. Stuff those documents into the prompt as context.
# 3. Ask the model to answer only from that context.


def format_docs(docs: list[Document]) -> str:
    return "\n\n".join(
        f"Source: {doc.metadata['source']}\n{doc.page_content}" for doc in docs
    )


documents = [
    Document(
        page_content="RAG means retrieval-augmented generation: retrieve context first, then generate.",
        metadata={"source": "rag_definition.txt"},
    ),
    Document(
        page_content="Good RAG answers cite sources and say when the context is insufficient.",
        metadata={"source": "rag_quality.txt"},
    ),
    Document(
        page_content="Few-shot prompting shows examples in the prompt so the model can imitate a pattern.",
        metadata={"source": "prompting.txt"},
    ),
]

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vector_store = FAISS.from_documents(documents, embeddings)
retriever = vector_store.as_retriever(search_kwargs={"k": 2})

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Answer the question using only the context below. "
            "If the answer is not in the context, say you do not know.\n\n"
            "Context:\n{context}",
        ),
        ("human", "{question}"),
    ]
)

llm = ChatOpenAI(model="gpt-4o-mini")

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough(),
    }
    | prompt
    | llm
    | StrOutputParser()
)

answer = rag_chain.invoke("What makes a RAG answer trustworthy?")
print(answer)

