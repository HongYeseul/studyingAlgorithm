# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        result = 0

        def dfs(node:TreeNode, current_sum:int)-> int:
            if node == None:
                return 0
            cnt = 0
            current_sum += node.val
            # return 조건
            if current_sum == targetSum:
                cnt+=1

            # 다음 노드 (좌, 우)
            return cnt + dfs(node.left, current_sum) + dfs(node.right, current_sum)
        
        # 모든 노드를 돌면서 현재 노드를 root로 생각하고 재시작
        def visitAllNode(node):
            nonlocal result
            if node == None:
                return
            result += dfs(node, 0)

            visitAllNode(node.left)
            visitAllNode(node.right)

        visitAllNode(root)
        return result

