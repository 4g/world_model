import argparse
import unittest

from evaluate import evaluate, load_agent, load_game


class EvaluateTest(unittest.TestCase):
    def test_loads_named_agent_and_game(self):
        agent_class = load_agent("random_agent")
        env_class = load_game("word_world")

        self.assertEqual(agent_class.__name__, "Agent")
        self.assertEqual(env_class.__name__, "WordWorldEnv")

    def test_evaluate_returns_score_fields(self):
        args = argparse.Namespace(
            agent="random_agent",
            game="word_world",
            episodes=2,
            seed=10,
        )

        results = evaluate(args)

        self.assertEqual(results["episodes"], 2.0)
        self.assertIn("score", results)
        self.assertIn("completion_rate", results)
        self.assertIn("best_reward", results)
        self.assertIn("worst_reward", results)


if __name__ == "__main__":
    unittest.main()
