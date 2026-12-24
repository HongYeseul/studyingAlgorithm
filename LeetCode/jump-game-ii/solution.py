class Solution:
    def jump(self, nums: list[int]) -> int:
        farthest = 0
        start = 0
        result = 0

        while (start < len(nums)-1):
            if start + nums[start] >= len(nums)-1:
                return result + 1
            
            n = nums[start]

            idx = 0
            f = farthest
            for i in range(1, n+1):
                position = start + i
                reach = position + nums[position]

                if reach > farthest:
                    farthest = reach
                    idx = position

            if f != farthest:
                start = idx
                result += 1
            
        
        return result
