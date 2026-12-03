class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        # Floyd's Cycle Detection
        slow = fast = 0

        # 사이클 내부 교차점 찾기
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        # 사이클 진입점 찾기: slow 처음부터
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
