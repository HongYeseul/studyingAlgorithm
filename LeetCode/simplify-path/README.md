# 71. Simplify Path

- 플랫폼: LeetCode
- 난이도: Medium
- 문제: https://leetcode.com/problems/simplify-path

## 문제 설명

You are given an <em>absolute</em> path for a Unix-style file system, which always begins with a slash `'/'`. Your task is to transform this absolute path into its <strong>simplified canonical path</strong>.

The <em>rules</em> of a Unix-style file system are as follows:

- A single period `'.'` represents the current directory.
- A double period `'..'` represents the previous/parent directory.
- Multiple consecutive slashes such as `'//'` and `'///'` are treated as a single slash `'/'`.
- Any sequence of periods that does <strong>not match</strong> the rules above should be treated as a <strong>valid directory or</strong> <strong>file</strong> <strong>name</strong>. For example, `'...'`and `'....'` are valid directory or file names.

The simplified canonical path should follow these <em>rules</em>:

- The path must start with a single slash `'/'`.
- Directories within the path must be separated by exactly one slash `'/'`.
- The path must not end with a slash `'/'`, unless it is the root directory.
- The path must not have any single or double periods (`'.'` and `'..'`) used to denote current or parent directories.

Return the <strong>simplified canonical path</strong>.

<strong>Example 1:</strong>

<strong>Input:</strong> path = "/home/"

<strong>Output:</strong> "/home"

<strong>Explanation:</strong>

The trailing slash should be removed.

<strong>Example 2:</strong>

<strong>Input:</strong> path = "/home//foo/"

<strong>Output:</strong> "/home/foo"

<strong>Explanation:</strong>

Multiple consecutive slashes are replaced by a single one.

<strong>Example 3:</strong>

<strong>Input:</strong> path = "/home/user/Documents/../Pictures"

<strong>Output:</strong> "/home/user/Pictures"

<strong>Explanation:</strong>

A double period `".."` refers to the directory up a level (the parent directory).

<strong>Example 4:</strong>

<strong>Input:</strong> path = "/../"

<strong>Output:</strong> "/"

<strong>Explanation:</strong>

Going one level up from the root directory is not possible.

<strong>Example 5:</strong>

<strong>Input:</strong> path = "/.../a/../b/c/../d/./"

<strong>Output:</strong> "/.../b/d"

<strong>Explanation:</strong>

`"..."` is a valid name for a directory in this problem.

<strong>Constraints:</strong>

- `1 <= path.length <= 3000`
- `path` consists of English letters, digits, period `'.'`, slash `'/'` or `'_'`.
- `path` is a valid absolute Unix path.

출처: LeetCode, https://leetcode.com/problems/simplify-path
