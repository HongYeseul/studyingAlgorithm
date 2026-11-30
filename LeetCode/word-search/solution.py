class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        visited = [[False] * len(board[0]) for _ in range(len(board))]
        words = list(word)

        # 상하좌우를 위한 방향 벡터
        dx = [-1, 1, 0, 0]
        dy = [0, 0, -1, 1]
        # size
        N = len(board)
        M = len(board[0])

        # 모든 node 들을 돌면서 visited에 표시 후 word 전체 볼 수 있는지 확인
        def dfs(x: int, y: int, nextW: int) -> bool:
            # return 조건
            if board[x][y] != words[nextW]:
                return False
            if visited[x][y]:
                return False
            if nextW == len(words)-1:
                print(nextW, len(words)-1)
                return True
            # visited 처리
            visited[x][y] = True

            # 다음 node 탐색
            for i in range(4):
                nx = x + dx[i]
                ny = y + dy[i]

                # 배열 범위(0 <= nx < N, 0 <= ny < M) 안에 있는지 확인
                if 0 <= nx < N and 0 <= ny < M:
                    if dfs(nx, ny, nextW +1):
                        return True

            visited[x][y] = False
            return False
            
        
        for i in range (0, len(board)):
            for j in range (0, len(board[0])):
                if dfs(i, j, 0):
                    print(visited)
                    return True
        
        return False
