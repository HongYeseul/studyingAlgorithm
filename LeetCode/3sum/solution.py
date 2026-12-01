class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # 3개의 숫자를 더해 0을 만들자
        result = set()
        nums.sort()

        for i in range (0, len(nums)):
            # 같은 숫자 넣지 않기
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # 첫번째 계산 대상 숫자 양수는 불가능
            if nums[i] > 0:
                continue
            seen = set()

            for j in range (i+1, len(nums)):
                target = 0 - (nums[i] + nums[j])

                # 지나온 수 set에 넣기
                if target in seen:
                    result.add(tuple(sorted([nums[i], nums[j], target])))
                
                seen.add(nums[j])

        return [list(item) for item in result]
