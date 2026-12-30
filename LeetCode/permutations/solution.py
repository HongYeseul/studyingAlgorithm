class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        visited = [False] * len(nums)
        result = []

        def func(idx: int, arr: list[int]):
            # return 조건
            if len(arr) == len(nums):
                result.append(arr.copy())
                return

            # 다음 노드
            for i in range(0, len(nums)):
                if visited[i]:
                    continue
                
                visited[i] = True
                func(i, arr + [nums[i]])
            
                visited[i] = False
        
        func(0, [])
        return result
