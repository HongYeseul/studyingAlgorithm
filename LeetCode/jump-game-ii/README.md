# 45. Jump Game II

- 플랫폼: LeetCode
- 난이도: Medium
- 문제: https://leetcode.com/problems/jump-game-ii

## 문제 설명

You are given a <strong>0-indexed</strong> array of integers `nums` of length `n`. You are initially positioned at index 0.

Each element `nums[i]` represents the maximum length of a forward jump from index `i`. In other words, if you are at index `i`, you can jump to any index `(i + j)` where:

- `0 <= j <= nums[i]` and
- `i + j < n`

Return <em>the minimum number of jumps to reach index</em> `n - 1`. The test cases are generated such that you can reach index `n - 1`.

<strong>Example 1:</strong>

```
Input:nums = [2, 3, 1, 1, 4]Output: 2
Explanation: The minimum number of jumps to reach the last index is 2. Jump 1 step from index 0 to 1, then 3 steps to the last index.
```

<strong>Example 2:</strong>

```
Input:nums = [2, 3, 0, 1, 4]Output: 2
```

<strong>Constraints:</strong>

- `1 <= nums.length <= 104`
- `0 <= nums[i] <= 1000`
- It's guaranteed that you can reach `nums[n - 1]`.

출처: LeetCode, https://leetcode.com/problems/jump-game-ii
