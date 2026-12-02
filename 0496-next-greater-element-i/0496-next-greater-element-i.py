class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        greater = {}
        stack = []
        for num in nums2:
            while stack and num > stack[-1]:
                small_num = stack.pop()
                greater[small_num] = num
            stack.append(num)
        return [greater.get(num,-1) for num in nums1]