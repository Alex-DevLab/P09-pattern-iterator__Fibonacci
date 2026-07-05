import unittest

from fibonacci import FibonacciSeq


class TestFibonacciSeq(unittest.TestCase):
    def test_negative_amount_raises_value_error(self):
        with self.assertRaises(ValueError) as ctx:
            FibonacciSeq(-1)

        self.assertEqual("Amount should be positive number", str(ctx.exception))

    def test_iterator_returns_self(self):
        seq = FibonacciSeq(3)

        self.assertIs(iter(seq), seq)

    def test_zero_amount_produces_no_values(self):
        self.assertEqual([], list(FibonacciSeq(0)))

    def test_single_item_sequence(self):
        self.assertEqual([0], list(FibonacciSeq(1)))

    def test_first_five_numbers(self):
        self.assertEqual([0, 1, 1, 2, 3, 5], list(FibonacciSeq(6)))

    def test_iterator_is_exhausted_after_amount_items(self):
        seq = FibonacciSeq(2)

        self.assertEqual(0, next(seq))
        self.assertEqual(1, next(seq))

        with self.assertRaises(StopIteration):
            next(seq)


if __name__ == "__main__":
    unittest.main()
