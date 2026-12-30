import unittest

from exam import minimum_exam


class TestMinimumExam(unittest.TestCase):
    def test_regular_case(self):
        self.assertEqual(minimum_exam(3, 6, 4), 4)
