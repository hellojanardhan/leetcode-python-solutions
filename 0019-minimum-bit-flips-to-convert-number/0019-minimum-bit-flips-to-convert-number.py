class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        count = 0
        ans = start ^ goal

        while ans:
            count += ans & 1
            ans >>= 1
        return count