class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # 3개의 숫자를 더해 0을 만들자
        result = set()

        for i in range (0, len(nums)):
            seen = set()

            for j in range (i+1, len(nums)):
                target = 0 - (nums[i] + nums[j])

                # 지나온 수 set에 넣기
                if target in seen:
                    result.add(tuple(sorted([nums[i], nums[j], target])))
                
                seen.add(nums[j])

        return [list(item) for item in result]
