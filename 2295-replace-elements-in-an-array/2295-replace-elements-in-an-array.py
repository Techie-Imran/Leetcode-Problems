class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {}
        for idx, val in enumerate(nums):
            d[val] = idx
        for old, new in operations:
            nums[d[old]] = new
            d[new] = d[old]
        return nums