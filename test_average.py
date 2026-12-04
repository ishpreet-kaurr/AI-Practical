import unittest
from average import average

class TestAverage(unittest.TestCase):

    def test_positive(self):
        self.assertEqual(average([10, 20]), 15)

    def test_negative(self):
        self.assertEqual(average([-10, -20]), -15)

    def test_mixed(self):
        self.assertEqual(average([10, 20, 30]), 20)

if __name__ == "__main__":
    unittest.main()