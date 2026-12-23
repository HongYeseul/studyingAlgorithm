# 3673 나눌 수 있는 부분 수열

length = int(input())
x = []
y = []

arr = []
for _ in range(length):
    x1, y1 = map(int, input().split())
    arr.append([x1, y1])
    x.append(x1)
    y.append(y1)

x.sort()
y.sort()

# x 정렬 중 중앙값
distanceX = 0
for x1, y1 in arr:
    # 해당 위치에서 arr 사람들 거리 구하기
    distanceX += (abs(x1 - x[length // 2]))

# y 정렬 중 중앙값
distanceY = 0
for x1, y1 in arr:
    # 해당 위치에서 arr 사람들 거리 구하기
    distanceY += (abs(y1 - y[length // 2]))

print(distanceX + distanceY)
