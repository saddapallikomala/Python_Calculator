
import unittest

from calculator import operations


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(operations.add(10, 5), 15)

    def test_subtraction(self):
        self.assertEqual(operations.subtract(10, 5), 5)

    def test_multiplication(self):
        self.assertEqual(operations.multiply(10, 5), 50)

    def test_division(self):
        self.assertEqual(operations.divide(10, 5), 2)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            operations.divide(10, 0)

    def test_modulus(self):
        self.assertEqual(operations.modulus(10, 3), 1)

    def test_power(self):
        self.assertEqual(operations.power(2, 3), 8)

    def test_square_root(self):
        self.assertEqual(operations.square_root(25), 5)

    def test_negative_square_root(self):
        with self.assertRaises(ValueError):
            operations.square_root(-25)


if __name__ == "__main__":
    unittest.main()
