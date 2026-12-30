n, m, k = map(int, input().split())
result = 0

for x in range(0, k +1):
    female = n - x
    male = m - (k-x)

    team_f = female // 2
    r = min(team_f, male)
    result = max(r, result)

print(result)
