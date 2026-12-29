from two_sum_ii_input_array_is_sorted import Solution


def test_examples():
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [1, 2]
    assert s.twoSum([2, 3, 4], 6) == [1, 3]
    assert s.twoSum([-1, 0], -1) == [1, 2]


def test_duplicates_and_large():
    s = Solution()
    assert s.twoSum([1, 2, 2, 9], 4) == [2, 3]
    big = list(range(1, 200_001))
    assert s.twoSum(big, 399_999) == [199_999, 200_000]
