from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c = Counter(nums)
        result = []

        for a, num in c.most_common(k):
            result.append(a)
        
        return result
