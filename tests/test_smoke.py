import os
import sys
import unittest
from pathlib import Path

from scapy.all import IP, TCP, Raw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core.features import extract_features
from core.engine import predict


class SmokeTests(unittest.TestCase):
    def test_feature_extraction_and_prediction(self):
        packet = IP(dst="1.1.1.1") / TCP(dport=80) / Raw(b"hello")
        features, meta = extract_features(packet)

        self.assertIsNotNone(features)
        self.assertIn("src", meta)
        self.assertIn("dst", meta)

        pred, prob, risk = predict(features)
        self.assertIn(pred, (0, 1))
        self.assertGreaterEqual(prob, 0.0)
        self.assertLessEqual(prob, 1.0)
        self.assertGreaterEqual(risk, 0)
        self.assertLessEqual(risk, 100)


if __name__ == "__main__":
    unittest.main()
