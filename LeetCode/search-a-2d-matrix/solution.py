class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # 이진 탐색 활용
        left = 0
        right = len(matrix)-1
        height = 0

        # x축 검색
        while left <= right:
            midX = (left + right) // 2

            # 중간 값이 target보다 크면
            if target < matrix[midX][0]:
                right = midX - 1
            elif target > matrix[midX][0]:
                height = midX # 현재 행을 후보로 기억
                left = midX + 1
            else:
                return True
        
        leftY = 0
        rightY = len(matrix[0])-1
        if rightY < 1:
            return False
        while leftY <= rightY:
            mid = (leftY + rightY) // 2
            
            if target < matrix[height][mid]:
                rightY = mid - 1
            elif target > matrix[height][mid]:
                leftY = mid + 1
            else:
                return True
        
        return False
