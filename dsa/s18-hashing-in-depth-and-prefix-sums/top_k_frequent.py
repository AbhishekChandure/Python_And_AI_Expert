class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        dictionary = {}
        for n in nums:
            dictionary[n] = dictionary.get(n, 0) + 1
        # sort the numbers by their count, highest first, and keep the first k
        keys = sorted(dictionary, key=dictionary.get, reverse=True)[:k]
        return keys
