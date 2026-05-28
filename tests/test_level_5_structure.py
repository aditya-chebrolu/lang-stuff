import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEVEL_DIR = ROOT / "05_tools"


class Level5StructureTest(unittest.TestCase):
    def read_lesson(self, name: str) -> str:
        return (LEVEL_DIR / name).read_text()

    def test_level_5_contains_all_tool_lessons(self):
        expected_files = [
            "01_custom_tool.py",
            "02_tool_calling_chain.py",
            "03_tool_executor.py",
            "04_built_in_tools.py",
        ]

        for filename in expected_files:
            with self.subTest(filename=filename):
                self.assertTrue((LEVEL_DIR / filename).is_file(), f"Missing {filename}")

    def test_custom_tool_lesson_defines_decorated_tools(self):
        source = self.read_lesson("01_custom_tool.py")

        self.assertIn("@tool", source)
        self.assertIn("def get_weather", source)
        self.assertIn(".invoke(", source)

    def test_tool_calling_lesson_binds_tools_to_model(self):
        source = self.read_lesson("02_tool_calling_chain.py")

        self.assertIn("ChatOpenAI", source)
        self.assertIn("bind_tools", source)
        self.assertIn("tool_calls", source)

    def test_tool_executor_lesson_runs_model_requested_tools(self):
        source = self.read_lesson("03_tool_executor.py")

        self.assertIn("ToolMessage", source)
        self.assertIn("tool_calls", source)
        self.assertIn("tool_map", source)

    def test_built_in_tools_lesson_uses_community_tools(self):
        source = self.read_lesson("04_built_in_tools.py")

        self.assertIn("DuckDuckGoSearchRun", source)
        self.assertIn("WikipediaQueryRun", source)
        self.assertIn("WikipediaAPIWrapper", source)


if __name__ == "__main__":
    unittest.main()
