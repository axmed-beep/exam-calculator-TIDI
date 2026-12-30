import unittest

from exam import minimum_exam


class TestMinimumExam(unittest.TestCase):
    def test_regular_case(self):
        self.assertEqual(minimum_exam(3, 6, 4), 4)

    def test_minimum(self):
        self.assertEqual(minimum_exam(0, 0, 0), 0)

    def test_maximum(self):
        self.assertEqual(minimum_exam(10, 10, 10), 10)

    def test_already_reached(self):
        self.assertEqual(minimum_exam(10, 10, 3), 0)

    def test_unreachable(self):
        self.assertIsNone(minimum_exam(0, 0, 8))

    def test_need_ten(self):
        self.assertEqual(minimum_exam(0, 0, 7), 10)

    def test_exact_target(self):
        self.assertEqual(minimum_exam(1, 1, 1), 1)
