class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        size = len(nums)
        left = [0] * size
        right = [0] * size

        # 왼쪽 누적
        for i in range(size):
            if nums[i] == 1:
                if i == 0:
                    left[i] = 1
                else:
                    left[i] = left[i-1] + 1

        # 오른쪽 누적
        for i in range(size-1, -1, -1):
            if nums[i] == 1:
                if i == size-1:
                    right[i] = 1
                else:
                    right[i] = right[i+1] +1

        result = 0
        # 왼/오 보면서 제일 긴 거 찾기
        for i in range(size):
            if nums[i] == 0:
                l = left[i-1] if i > 0 else 0
                r = right[i+1] if i < size-1 else 0
                result = max(result, l + r)

        if result == 0 and nums[0] == 1:
            return size -1        
        return result
