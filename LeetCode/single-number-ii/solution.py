class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        counts = {}

        for x in nums:
            counts[x] = counts.get(x, 0) + 1

        result = [k for k, v in counts.items() if v == 1]
        return result[0]
