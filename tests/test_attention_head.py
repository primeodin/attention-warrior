import unittest

from attention_warrior.core import AttentionHead


class AttentionHeadTests(unittest.TestCase):
    def test_readme_example(self):
        query = [1, 0, 1]
        keys = [[1, 0, 0], [0, 1, 0], [1, 0, 1]]
        values = [[1, 0], [0, 1], [1, 1]]
        output, weights = AttentionHead(3).attend(query, keys, values)

        self.assertEqual(len(weights), 3)
        self.assertLess(abs(sum(weights) - 1.0), 1e-9)
        expected_weights = [0.2991597123103478, 0.1679434501477444, 0.5328968375419079]
        for actual, expected in zip(weights, expected_weights):
            self.assertAlmostEqual(actual, expected, delta=1e-12)

        self.assertEqual(len(output), 2)
        self.assertAlmostEqual(output[0], 0.8320565498522556, delta=1e-12)
        self.assertAlmostEqual(output[1], 0.7008402876896522, delta=1e-12)
