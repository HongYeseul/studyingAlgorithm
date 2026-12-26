class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []
        size = len(nums)

        def recursive(selected: list[int]):
            if len(selected) == size:
                result.append(selected.copy())
                return
            
            for x in nums:
                if x not in selected:
                    selected.append(x)
                    recursive(selected)
                    selected.remove(x)
        
        for x in nums:
            recursive([x])
        
        return result
