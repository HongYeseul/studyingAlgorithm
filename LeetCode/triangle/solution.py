class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        result = [[0] * len(row) for row in triangle ]
        result[0][0] = triangle[0][0]

        for i in range(1, len(triangle)):
            for j in range(0, len(triangle[i])):
                # 누적합 만들기
                if j == 0:
                    result[i][j] = result[i-1][j] + triangle[i][j]

                elif j == len(triangle[i])-1:
                    result[i][j] = result[i-1][j-1] + triangle[i][j]

                else:
                    a = result[i-1][j]
                    b = result[i-1][j-1]
                    result[i][j] = triangle[i][j] + min(a, b)
        
        return min(result[len(result)-1])
