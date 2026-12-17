class Solution:
    def jump(self, nums: list[int]) -> int:
        cnt = 0
        end = 0
        farthest = 0

        for idx in range(len(nums) -1):
            # 한 번 더 점프했을 때 도달 가능한 최대 위치 갱신
            farthest = max(farthest, idx + nums[idx])

            # 현재 점프 횟수로 도달 가능한 모든 위치를 탐색했다면
            if end == idx:
                cnt += 1
                end = farthest
        
        return cnt
