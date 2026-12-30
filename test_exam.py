import subprocess
import sys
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


def run_exam(data):
    result = subprocess.run(
        [sys.executable, "exam.py"],
        input=data,
        text=True,
        capture_output=True,
        check=True,
    )
    return result.stdout


class TestConsole(unittest.TestCase):
    def test_number(self):
        self.assertEqual(run_exam(" 3 \n6\n4\n"), "4\n")

    def test_zero(self):
        self.assertEqual(run_exam("10\n10\n3\n"), "0\n")

    def test_impossible(self):
        self.assertEqual(run_exam("0\n0\n8\n"), "Недостижимо\n")

    def test_negative(self):
        self.assertEqual(run_exam("-1\n5\n4\n"), "Ошибка ввода\n")

    def test_too_high(self):
        self.assertEqual(run_exam("3\n11\n4\n"), "Ошибка ввода\n")

    def test_invalid_target(self):
        self.assertEqual(run_exam("3\n6\n11\n"), "Ошибка ввода\n")

    def test_letters(self):
        self.assertEqual(run_exam("abc\n5\n4\n"), "Ошибка ввода\n")

    def test_fraction(self):
        self.assertEqual(run_exam("3.5\n5\n4\n"), "Ошибка ввода\n")

    def test_empty_line(self):
        self.assertEqual(run_exam("3\n\n4\n"), "Ошибка ввода\n")

    def test_no_input(self):
        self.assertEqual(run_exam(""), "Ошибка ввода\n")

    def test_missing_target(self):
        self.assertEqual(run_exam("3\n6\n"), "Ошибка ввода\n")
