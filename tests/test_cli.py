import json
import subprocess
import sys
import unittest
from pathlib import Path


class AttentionCliTests(unittest.TestCase):
    def test_attend_table(self):
        run = subprocess.run(
            [sys.executable, "main.py", "--attend"],
            cwd=Path(__file__).resolve().parents[1],
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
        )
        header, *rows, output = run.stdout.splitlines()
        self.assertEqual(header.split(), ["key", "score", "weight"])
        self.assertEqual(len(rows), 3)
        scores = [0.577, 0.000, 1.155]
        weights = [0.299160, 0.167943, 0.532897]
        for index, row in enumerate(rows):
            key, score, weight = row.split()
            self.assertEqual(int(key), index)
            self.assertEqual(float(score), scores[index])
            self.assertEqual(float(weight), weights[index])
        label, vector = output.split(maxsplit=1)
        self.assertEqual(label, "out")
        self.assertEqual(json.loads(vector), [0.832057, 0.700840])
