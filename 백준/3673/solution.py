# 3673 나눌 수 있는 부분 수열

c = int(input())

for _ in range(c):
    d, n = map(int, input().split())
    nums = list(map(int, input().split()))

    # 누적합
    s = 0
    mod = [0] * d
    mod[0] = 1

    # 누적합 등장 횟수 집계
    for i in range(len(nums)):
        s = (s + nums[i]) % d

        # 나머지가 같은 구간 더하기
        mod[s] += 1

    result = 0
    # 각 횟수 중 2개 고르기
    for count in mod:
        result += count * (count-1) // 2
    
    print(result)
