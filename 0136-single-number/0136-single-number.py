class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        xor = 0
        for bit in range(len(nums)):
            xor = xor^nums[bit]
        return xor