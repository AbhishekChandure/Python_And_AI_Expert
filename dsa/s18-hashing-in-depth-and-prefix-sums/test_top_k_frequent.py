from top_k_frequent import Solution


def test_example():
    assert sorted(Solution().topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]


def test_single():
    assert Solution().topKFrequent([1], 1) == [1]


def test_negatives_and_k_equals_unique_count():
    assert sorted(Solution().topKFrequent([-1, -1, 4, 4, 4, 9], 3)) == [-1, 4, 9]


def test_large_input():
    nums = [7] * 50_000 + [3] * 30_000 + list(range(10_000))
    assert sorted(Solution().topKFrequent(nums, 2)) == [3, 7]
