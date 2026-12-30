import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app import answer


class TestRagAssistant(unittest.TestCase):
    def test_regression_testing_answer_comes_from_qa_notes(self):
        result = answer("What is regression testing?")
        self.assertIn("regression", result["answer"].lower())
        self.assertEqual(result["citations"][0]["source"], "manual-qa-basics.md")

    def test_bedrock_answer_comes_from_aws_notes(self):
        result = answer("How does Amazon Bedrock Knowledge Bases work with S3?")
        self.assertIn("bedrock", result["answer"].lower())
        self.assertEqual(result["citations"][0]["source"], "aws-bedrock-rag.md")

    def test_unknown_topic_does_not_invent_answer(self):
        result = answer("What is the capital of France?")
        self.assertEqual(result["citations"], [])
        self.assertIn("nahi mila", result["answer"])


if __name__ == "__main__":
    unittest.main()
