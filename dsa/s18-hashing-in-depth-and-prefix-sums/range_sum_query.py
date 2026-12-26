class NumArray:

    def __init__(self, nums: list[int]):
        self.nums:list[int] = nums


    def sumRange(self, left: int, right: int) -> int:
        total = 0
        for num in self.nums[left:right+1]:
            total += num

        return total

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
