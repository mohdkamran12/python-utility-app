import unittest

from utility_app.calculator import CalculatorError, calculate


class CalculatorTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate("+", 2, 3), 5)

    def test_division_by_zero(self):
        with self.assertRaises(CalculatorError):
            calculate("/", 5, 0)

    def test_invalid_operation(self):
        with self.assertRaises(CalculatorError):
            calculate("^", 2, 3)


if __name__ == "__main__":
    unittest.main()
