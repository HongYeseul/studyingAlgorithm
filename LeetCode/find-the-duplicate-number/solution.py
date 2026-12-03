class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        arr = sorted(nums)

        for i in range (1, len(arr)):
            if arr[i-1] == arr[i]:
                return arr[i]
        return 0
