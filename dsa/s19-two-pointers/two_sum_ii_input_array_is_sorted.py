class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) - 1
        index = []
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                index = [left + 1, right + 1]
                break
            elif total < target:
                left += 1
            else:
                right -= 1
        return index
