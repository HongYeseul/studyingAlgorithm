# 17286 유미
import math
start = list(map(int, input().split()))

arr = []
for _ in range(3):
    x, y = map(int, input().split())
    arr.append([x, y])

result = float('inf')
for i in range(0, 3):
    for j in range(0, 3):
        for k in range(0, 3):
            if i == j or j == k or i == k:
                continue
            # 각 순서별 최소 거리 구하기
            # i -> j -> k 순서
            distance = math.sqrt(abs(arr[i][0] - start[0]) **2 + abs(arr[i][1] - start[1]) **2)
            distance += math.sqrt( abs(arr[i][0] - arr[j][0]) **2 + abs(arr[i][1] - arr[j][1])**2 )
            distance += math.sqrt( abs(arr[j][0] - arr[k][0])**2 + abs(arr[j][1] - arr[k][1])**2)
            result = min(result, distance)


print(int(result))
