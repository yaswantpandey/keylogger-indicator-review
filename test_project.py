import csv
import unittest
from pathlib import Path

import main as detector


def sample(filename):
    with Path(__file__).with_name(filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class ProjectTests(unittest.TestCase):
    def test_14_telemetry(self):
        alerts = detector.detect(sample("events.csv"))
        self.assertEqual([a["priority"] for a in alerts], ["review", "high"])
        with self.assertRaises(ValueError):
            detector.detect([{}])
