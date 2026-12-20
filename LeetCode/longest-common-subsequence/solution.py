from functools import cache

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        arr1 = list(text1)
        arr2 = list(text2)

        @cache
        def dp(i, j):
            if i >= len(arr1) or j >= len(arr2):
                return 0
            if arr1[i] == arr2[j]:
                return 1 + dp(i+1, j+1)

            if arr1[i] != arr2[j]:
                # 1번 - a의 첫번째 생략 dp(i + 1, j)
                skip_first = dp(i+1, j)
                # 2번 - b의 첫번째 생략 dp(i, j + 1)
                skip_second = dp(i, j+1)
                return max(skip_first, skip_second)

        return dp(0, 0)
