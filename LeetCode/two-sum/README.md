# 1. Two Sum

- 플랫폼: LeetCode
- 난이도: Easy
- 문제: https://leetcode.com/problems/two-sum

## 문제 설명

You are given an array of integers `nums` and an integer `target`, return <em>indices of the two numbers such that they add up to `target`</em>.

You may assume that each input would have <strong><em>exactly</em> one solution</strong>, and you may not use the <em>same</em> element twice.

You can return the answer in any order.

<strong>Example 1:</strong>

<strong>Input:</strong> `nums = [2,7,11,15], target = 9`

<strong>Output:</strong> `[0,1]`

<strong>Explanation:</strong>

The sum of `nums[0]` and `nums[1]` is `2 + 7 = 9`, which equals the target. Therefore, the indices `[0, 1]` are returned.

<strong>Example 2:</strong>

<strong>Input:</strong> `nums = [3,2,4], target = 6`

<strong>Output:</strong> `[1,2]`

<strong>Explanation:</strong>

The sum of `nums[1]` and `nums[2]` is `2 + 4 = 6`, which equals the target. Therefore, the indices `[1, 2]` are returned.

<strong>Example 3:</strong>

<strong>Input:</strong> `nums = [3,3], target = 6`

<strong>Output:</strong> `[0,1]`

<strong>Explanation:</strong>

The sum of `nums[0]` and `nums[1]` is `3 + 3 = 6`, which equals the target. Therefore, the indices `[0, 1]` are returned.

<strong>Constraints:</strong>

- `2 <= nums.length <= 104`
- `-109 <= nums[i] <= 109`
- `-109 <= target <= 109`
- <strong>Only one valid answer exists.</strong>

<strong>Follow-up:</strong> Can you come up with an algorithm that is less than `O(n2)` time complexity?

출처: LeetCode, https://leetcode.com/problems/two-sum
