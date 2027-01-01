# 62. Unique Paths

- 플랫폼: LeetCode
- 난이도: Medium
- 문제: https://leetcode.com/problems/unique-paths

## 문제 설명

There is a robot on an `m x n` grid. The robot is initially located at the <strong>top-left corner</strong> (i.e., `grid[0][0]`). The robot tries to move to the <strong>bottom-right corner</strong> (i.e., `grid[m - 1][n - 1]`). The robot can only move either down or right at any point in time.

Given the two integers `m` and `n`, return <em>the number of possible unique paths that the robot can take to reach the bottom-right corner</em>.

The test cases are generated so that the answer will be less than or equal to `2 * 109`.

<strong>Example 1:</strong>

![](https://assets.leetcode.com/uploads/2018/10/22/robot_maze.png)

```
Input: m = 3, n = 7
Output: 28
```

<strong>Example 2:</strong>

```
Input: m = 3, n = 2
Output: 3
Explanation: From the top-left corner, there are a total of 3 ways to reach the bottom-right corner:
1. Right -> Down -> Down
2. Down -> Down -> Right
3. Down -> Right -> Down
```

<strong>Constraints:</strong>

- `1 <= m, n <= 100`

출처: LeetCode, https://leetcode.com/problems/unique-paths
