class Solution:
    def arrayNesting(self, nums: list[int]) -> int:
        length = 0
        n = len(nums)
        for k in range(n):
            count = 0
            while nums[k] != -1:
                count += 1
                temp = k
                k = nums[temp]
                nums[temp] = -1
            length = max(length, count)
        return length