class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        length = len(matrix)
        
        # 대각선 반전
        for i in range(0, length):
            for j in range(0, i):
                if i == j:
                    continue
                
                # 자리 반전
                temp = matrix[i][j]
                matrix[i][j] = matrix[j][i]
                matrix[j][i] = temp

        # for i in range(0, length):
        #     print(matrix[i])
        # print(">>>")

        # 가로 반전
        for i in range(0, length):
            for j in range(0, (length)//2):
                # x 자리는 그대로, y 자리는 length빼기
                temp = matrix[i][j]
                matrix[i][j] = matrix[i][length-1-j]
                matrix[i][length-1-j] = temp
        
        # for i in range(0, length):
        #     print(matrix[i])
