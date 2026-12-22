class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        seen = {}

        for idx in range(0, len(nums)):
            n = target - nums[idx]

            # hashMap에 존재하는지 확인
            if seen.get(n, -1) == -1:
                # 없으면 넣기
                seen[nums[idx]] = idx
            else: # 존재시 반환
                return [idx, seen[n]]
        
        return []
