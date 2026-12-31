n = int(input())
arr = []

for i in range (n):
    arr.append(list(map(int,input().split())))

result = 0

arr.sort()

tallest_height = 0
tallest_x = 0
for x, height in arr:
    if height >= tallest_height:
        tallest_height = height
        tallest_x = x

# 왼 -> 최고 기둥까지
start_idx, height = arr[0]
next_idx = 1
while height < tallest_height:
    next_x, next_height = arr[next_idx]

    if next_height > height:
        result += (next_x - start_idx) * height
        start_idx = next_x
        height = next_height
    next_idx += 1

left_tallest_idx = start_idx

# 오 -> 최고 기둥까지
start_idx, height = arr[-1]
next_idx = n - 2
while height < tallest_height:
    next_x, next_height = arr[next_idx]

    if next_height > height:
        result += (start_idx-next_x) * height
        start_idx = next_x
        height = next_height
    next_idx -= 1

right_tallest_idx = start_idx
middle = tallest_height * (right_tallest_idx - left_tallest_idx +1)

print(result + middle)
