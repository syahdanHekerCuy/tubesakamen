
import unittest

from algorithms import (
    fibonacci_iterative,
    fibonacci_recursive
)


class TestFibonacci(unittest.TestCase):

    def test_iterative(self):
        self.assertEqual(fibonacci_iterative(10), 55)

    def test_recursive(self):
        self.assertEqual(fibonacci_recursive(10), 55)

    def test_zero(self):
        self.assertEqual(fibonacci_iterative(0), 0)
        self.assertEqual(fibonacci_recursive(0), 0)

    def test_one(self):
        self.assertEqual(fibonacci_iterative(1), 1)
        self.assertEqual(fibonacci_recursive(1), 1)

    def test_negative(self):
        with self.assertRaises(ValueError):
            fibonacci_iterative(-1)

        with self.assertRaises(ValueError):
            fibonacci_recursive(-1)


if __name__ == "__main__":
    unittest.main()
