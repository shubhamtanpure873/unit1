import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import student_records as sr


class TestAverage(unittest.TestCase):
    def test_simple_average(self):
        self.assertAlmostEqual(sr.calculate_average([80, 90, 100]), 90.0)

    def test_all_zero(self):
        self.assertEqual(sr.calculate_average([0, 0, 0]), 0)

    def test_all_hundred(self):
        self.assertEqual(sr.calculate_average([100, 100, 100]), 100)


class TestGradeBoundaries(unittest.TestCase):
    def test_boundaries(self):
        cases = {100: "A+", 90: "A+", 89.99: "A", 80: "A", 79.99: "B",
                 70: "B", 69.99: "C", 60: "C", 59.99: "D", 50: "D",
                 49.99: "F", 0: "F"}
        for avg, grade in cases.items():
            with self.subTest(avg=avg):
                self.assertEqual(sr.calculate_grade(avg), grade)


class TestFindIndex(unittest.TestCase):
    def setUp(self):
        sr.rolls[:] = ["101", "102"]

    def tearDown(self):
        sr.rolls[:] = []

    def test_found(self):
        self.assertEqual(sr.find_index("102"), 1)

    def test_not_found(self):
        self.assertEqual(sr.find_index("999"), -1)


if __name__ == "__main__":
    unittest.main()
