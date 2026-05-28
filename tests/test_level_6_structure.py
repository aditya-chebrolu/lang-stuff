import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEVEL_DIR = ROOT / "06_rag"


class Level6StructureTest(unittest.TestCase):
    def read_lesson(self, name: str) -> str:
        return (LEVEL_DIR / name).read_text()

    def test_level_6_contains_all_rag_lessons(self):
        expected_files = [
            "01_embeddings.py",
            "02_vector_store.py",
            "03_retriever.py",
            "04_rag_chain.py",
            "05_contextual_compression.py",
        ]

        for filename in expected_files:
            with self.subTest(filename=filename):
                self.assertTrue((LEVEL_DIR / filename).is_file(), f"Missing {filename}")

    def test_embeddings_lesson_uses_openai_embeddings(self):
        source = self.read_lesson("01_embeddings.py")

        self.assertIn("OpenAIEmbeddings", source)
        self.assertIn("embed_query", source)
        self.assertIn("embed_documents", source)

    def test_vector_store_lesson_uses_faiss_with_documents(self):
        source = self.read_lesson("02_vector_store.py")

        self.assertIn("FAISS.from_documents", source)
        self.assertIn("Document", source)
        self.assertIn("similarity_search", source)

    def test_retriever_lesson_exposes_retriever_interface(self):
        source = self.read_lesson("03_retriever.py")

        self.assertIn("as_retriever", source)
        self.assertIn("search_kwargs", source)
        self.assertIn(".invoke(", source)

    def test_rag_chain_lesson_retrieves_context_and_generates_answer(self):
        source = self.read_lesson("04_rag_chain.py")

        self.assertIn("ChatPromptTemplate", source)
        self.assertIn("RunnablePassthrough", source)
        self.assertIn("StrOutputParser", source)
        self.assertIn("format_docs", source)

    def test_contextual_compression_lesson_uses_compression_retriever(self):
        source = self.read_lesson("05_contextual_compression.py")

        self.assertIn("ContextualCompressionRetriever", source)
        self.assertIn("EmbeddingsFilter", source)
        self.assertIn("base_retriever", source)


if __name__ == "__main__":
    unittest.main()
