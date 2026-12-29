import itertools
import random

from three_sum import Solution


def norm(triplets):
    return sorted(sorted(t) for t in triplets)


def test_examples():
    s = Solution()
    assert norm(s.threeSum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert s.threeSum([0, 1, 1]) == []
    assert norm(s.threeSum([0, 0, 0, 0])) == [[0, 0, 0]]


def test_matches_brute_force():
    rng = random.Random(19)
    nums = [rng.randint(-8, 8) for _ in range(40)]
    expected = {tuple(sorted(t)) for t in itertools.combinations(nums, 3) if sum(t) == 0}
    got = Solution().threeSum(nums)
    assert len(got) == len(expected) and {tuple(sorted(t)) for t in got} == expected
