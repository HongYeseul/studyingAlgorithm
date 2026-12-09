class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        # 상하좌우 매트릭스
        x_m = [-1, 1, 0, 0]
        y_m = [0, 0, -1, 1]
        x_len = len(board[0])
        y_len = len(board)
        visited = [[False] * len(board[0]) for _ in range(len(board))]

        if x_len <= 2 or y_len <= 2:
            return

        def dfs(x: int, y: int) -> bool :
            if visited[x][y] or board[x][y] == "X":
                return True
            visited[x][y] = True
            area.append((x, y))

            # return 조건 - 벽에 닫는다
            if x == 0 or y == 0 or x == y_len-1 or y == x_len-1:
                touches_edge = True
            else:
                touches_edge = False
            
            result = not touches_edge

            # 다음 노드 - 상하좌우
            for i in range(4):
                next_x = x + x_m[i]
                next_y = y + y_m[i]

                if 0 <= next_x < y_len and 0 <= next_y < x_len:
                    next_result = dfs(next_x, next_y)
                    result = next_result and result

            return result
        
        for i in range (1, y_len-1):
            for j in range (1, x_len-1):
                if board[i][j] == "X" or visited[i][j]:
                    continue
                area = []
                result = dfs(i, j)

                if result:
                    for x, y in area:
                        board[x][y] = "X"
