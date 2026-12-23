import unittest
from collections.abc import Sequence
from typing import Self


class SequenceIterator[T]:
    """Iterate over any sequence by index."""

    def __init__(self, sequence: Sequence[T]) -> None:
        self._sequence = sequence
        self._index = 0

    def __iter__(self) -> Self:
        return self

    def __next__(self) -> T:
        if self._index >= len(self._sequence):
            raise StopIteration
        item = self._sequence[self._index]
        self._index += 1
        return item


class TestSequenceIterator(unittest.TestCase):
    def test_yields_all_items(self) -> None:
        self.assertEqual(list(SequenceIterator([1, 2, 3])), [1, 2, 3])

    def test_is_exhausted_after_one_pass(self) -> None:
        it = SequenceIterator("ab")
        self.assertEqual(list(it), ["a", "b"])
        self.assertEqual(list(it), [])  # iterators only work once
        with self.assertRaises(StopIteration):
            next(it)


if __name__ == "__main__":
    unittest.main()  # finds and runs every TestCase class in the file
