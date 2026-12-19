"""
217. Contains Duplicate

Given an integer array nums,
return true if any value appears at least twice in the array,
and return false if every element is distinct.


"""

import unittest


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        for i in nums:
            nums.remove(i)
            if i in nums:
                return True
        return False


# test_calculator.py


class TestCalculator(unittest.TestCase,Solution):

    # Runs before each test method
    def setUp(self):
        self.nums_1 = [1,2,3,4]
        self.nums_2 = [1,1,1,3,3,4,3,2,4,2]
        self.test_class = Solution()

    # Test normal behavior
    def test_duplicate(self):
        self.assertEqual(self.test_class.containsDuplicate(self.nums_1),False)
        self.assertEqual(self.test_class.containsDuplicate(self.nums_2),True)
        print("test cases successed")


if __name__ == "__main__":
    unittest.main()
