N, M, L, K = map(int, input().split())
arr = []
arr_x = []
arr_y = []


for _ in range(K):
    a,b = map(int, input().split())
    arr.append([a,b])
    arr_x.append(a)
    arr_y.append(b)

result = 0

for x in arr_x:
    for y in arr_y:
        # 각 좌표에서 만들어진 정사각형 기준으로 좌표가 존재할 수있는가?
        cnt = 0
        for a,b in arr:
            end_x = x + L
            end_y = y + L

            if x <= a <= end_x and y <= b <= end_y:
                cnt += 1
        result = max(cnt, result)

print(K - result)
