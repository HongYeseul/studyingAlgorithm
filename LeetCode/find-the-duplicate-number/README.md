# 287. Find the Duplicate Number

- 플랫폼: LeetCode
- 난이도: Medium
- 문제: https://leetcode.com/problems/find-the-duplicate-number

## 문제 설명

Given an array of integers `nums` containing `n + 1` integers where each integer is in the range `[1, n]` inclusive.

There is only <strong>one repeated number</strong> in `nums`, return <em>this repeated number</em>.

You must solve the problem <strong>without</strong> modifying the array `nums` and using only constant extra space.

<strong>Example 1:</strong>

```
Input: nums = [1,3,4,2,2]
Output: 2
```

<strong>Example 2:</strong>

```
Input: nums = [3,1,3,4,2]
Output: 3
```

<strong>Example 3:</strong>

```
Input: nums = [3,3,3,3,3]
Output: 3
```

<strong>Constraints:</strong>

- `1 <= n <= 105`
- `nums.length == n + 1`
- `1 <= nums[i] <= n`
- All the integers in `nums` appear only <strong>once</strong> except for <strong>precisely one integer</strong> which appears <strong>two or more</strong> times.

<strong>Follow up:</strong>

- How can we prove that at least one duplicate number must exist in `nums`?
- Can you solve the problem in linear runtime complexity?

출처: LeetCode, https://leetcode.com/problems/find-the-duplicate-number
