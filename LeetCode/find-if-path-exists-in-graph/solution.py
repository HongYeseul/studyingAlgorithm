from collections import deque

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        visited = [False] * (n)
        q = deque()
        # 선 만들기
        e = [[i] for i in range(n)]
        for i in range(0, len(edges)):
            x, y = edges[i]
            e[x].append(y)
            e[y].append(x)

        q.append(source)
        while q:
            node = q.popleft()

            for x in e[node]:
                # 방문 대상 노드라면 return
                if x == destination:
                    return True
                if visited[x]:
                    continue
                visited[x] = True
                q.append(x)

        return False
