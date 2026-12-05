
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []
        n = len(nums)

        for num in range(1 << n):
            List = []

            for i in range(n):
                if num & (1 << i):
                    List.append(nums[i])

            ans.append(List)

        return ans
