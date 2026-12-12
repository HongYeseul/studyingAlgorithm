class Solution:
    def climbStairs(self, n: int) -> int:
        arr = [1, 2]
        dp = [0] * (n + 1)
        dp[0] = 1

        for i in range(1, n + 1):
            for num in arr:
                if i - num >= 0:
                    dp[i] += dp[i-num]

        return dp[n]
