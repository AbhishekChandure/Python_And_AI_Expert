"""
1. Two Sum

You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.

"""

from typing import List

class Solution:
    def twoSum(self, nums: list[int], target: int) -> List[int]:
        for idx,num_1 in enumerate(nums):
            for idx_2 , num_2 in enumerate(nums[idx+1:]):
                if num_1 + num_2 == target:
                    return [idx,idx_2+idx+1]
                    break
                else:
                    continue


if __name__ == "__main__":

    test_solution = Solution()
    print(test_solution.twoSum(nums = [2,7,11,15], target = 9))
    print(test_solution.twoSum(nums = [2,3,5,56,2,7,11,15], target = 58))
