# 437. Path Sum III

- 플랫폼: LeetCode
- 난이도: Medium
- 문제: https://leetcode.com/problems/path-sum-iii

## 문제 설명

Given the `root` of a binary tree and an integer `targetSum`, return <em>the number of paths where the sum of the values along the path equals</em> `targetSum`.

The path does not need to start or end at the root or a leaf, but it must go downwards (i.e., traveling only from parent nodes to child nodes).

<strong>Example 1:</strong>

![](https://assets.leetcode.com/uploads/2021/04/09/pathsum3-1-tree.jpg)

```
Input: root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8
Output: 3
Explanation: The paths that sum to 8 are shown.
```

<strong>Example 2:</strong>

```
Input: root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
Output: 3
```

<strong>Constraints:</strong>

- The number of nodes in the tree is in the range `[0, 1000]`.
- `-109 <= Node.val <= 109`
- `-1000 <= targetSum <= 1000`

출처: LeetCode, https://leetcode.com/problems/path-sum-iii
