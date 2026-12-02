# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        result = []

        def dfs(node: TreeNode, l: int):
            # return 조건
            if node == None:
                return

            # visit 기록
            if len(result) <= l:
                result.append([])
            if l % 2 == 0:
                result[l].append(node.val)
            else:
                result[l].insert(0, node.val)
            # 다음 조건
            dfs(node.left, l+1)
            dfs(node.right, l+1)
        
        dfs(root, 0)
        return result
