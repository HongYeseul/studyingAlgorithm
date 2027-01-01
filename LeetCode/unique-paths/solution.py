class Solution:
    def uniquePaths(self, m: int, n: int):
        visited = [[0]*n for _ in range(m)]

        def dfs(x, y) -> int:
            # return 조건
            if x == m-1 and y == n -1:
                return 1
            if x >= m or y >= n:
                return 0

            # visited
            if visited[x][y] > 0:
                return visited[x][y]

            # 다음 칸 - 오른쪽, 아래
            visited[x][y] = dfs(x+1, y) + dfs(x, y+1)
            return visited[x][y]

        return dfs(0, 0)
