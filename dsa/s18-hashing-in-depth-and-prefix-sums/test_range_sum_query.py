import random
from range_sum_query import NumArray


def test_example():
    arr = NumArray([-2, 0, 3, -5, 2, -1])
    assert arr.sumRange(0, 2) == 1
    assert arr.sumRange(2, 5) == -1
    assert arr.sumRange(0, 5) == -3


def test_single_element_ranges():
    arr = NumArray([4, 5, 6])
    assert [arr.sumRange(i, i) for i in range(3)] == [4, 5, 6]


def test_matches_brute_force():
    rng = random.Random(18)
    nums = [rng.randint(-100, 100) for _ in range(300)]
    arr = NumArray(nums)
    for _ in range(500):
        i = rng.randrange(300)
        j = rng.randrange(i, 300)
        assert arr.sumRange(i, j) == sum(nums[i:j + 1])
