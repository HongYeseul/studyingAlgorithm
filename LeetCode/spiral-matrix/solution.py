class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        result = []
        width_start= 0 # 가로
        width_end = len(matrix[0])
        length_start = 0 # 세로
        length_end = len(matrix)

        while width_start < width_end and length_start < length_end:
            # 1. 좌 -> 우: 가로
            for col in range(width_start, width_end):
                result.append(matrix[length_start][col])
            length_start += 1

            # 2. 상 -> 하: 세로
            for row in range(length_start, length_end):
                result.append(matrix[row][width_end-1])
            width_end -= 1

            # 3. 우 -> 좌: 가로 
            if length_start < length_end:
                for col in range(width_end-1, width_start-1, -1):
                    result.append(matrix[length_end-1][col])
                length_end -= 1

            # 4. 하 -> 상: 세로 
            if width_start < width_end:
                for row in range(length_end-1, length_start-1, -1):
                    result.append(matrix[row][width_start])
                width_start += 1
        
        return result
