N = int(input())
arr = []
s = set()

for _ in range(N):
    n = int(input())
    arr.append(n)
    s.add(n)

result = 0

for x in s:
    # 하나 수 제외하고 최대 연속 개수 구하기
    length = 0
    before = -1
    for i in range(0, N):
        if x == arr[i]:
            continue
        if before == arr[i]:
            length += 1
            result = max(length, result)
        else:
            before = arr[i]
            length = 1

if result == 0:
    print(1)
else:
    print(result)
