class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        visited = [False] * len(nums)
        result = []
        
        def func(arr: list[int]):
            # return 조건
            if len(arr) == len(nums):
                result.append(arr.copy())
                return
            
            used = set()

            # 다음 노드
            for i in range(0, len(nums)):
                # 중복 노드 x
                if visited[i]:
                    continue
                if nums[i] in used:
                    continue

                # visited 처리
                visited[i] = True
                used.add(nums[i])

                func(arr + [nums[i]])

                visited[i] = False
        
        func([])
        return result
