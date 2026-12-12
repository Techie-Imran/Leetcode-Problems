class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            nums[i] = abs(nums[i])
        nums.sort()
        prod1 = nums[-1]
        prod2 = nums[-2]
        res =  prod1 * prod2 * (10**5)
        return res