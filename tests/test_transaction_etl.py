import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples" / "python"))
from transaction_etl import transform, summarize

class TestETL(unittest.TestCase):
    def test_valid_and_rejected(self):
        rows = [
            {"transaction_id":"1", "customer_id":"A", "amount":"10.50", "status":"SUCCESS"},
            {"transaction_id":"1", "customer_id":"A", "amount":"10.50", "status":"SUCCESS"},
            {"transaction_id":"2", "customer_id":"B", "amount":"-1", "status":"SUCCESS"},
        ]
        clean, rejected = transform(rows)
        self.assertEqual((len(clean),len(rejected)),(1,2))
        self.assertEqual(str(summarize(clean)["A"]),"10.50")
    def test_non_finite_rejected(self):
        clean, rejected = transform([{"transaction_id":"3","customer_id":"C","amount":"NaN","status":"SUCCESS"}])
        self.assertEqual((len(clean),len(rejected)),(0,1))

if __name__ == '__main__': unittest.main()
