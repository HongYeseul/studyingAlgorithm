# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        
        def makeTree(pre, in_) -> TreeNode:
            if len(pre) == 0:
                return
            root_num = pre[0]
            root = TreeNode(root_num)
            idx = in_.index(root_num)
            left, right = in_[:idx], in_[idx+1:]
            # 다음 - 왼, 오
            root.left = makeTree(pre[1:len(left)+1], left)
            root.right = makeTree(pre[len(left)+1:], right)
            return root
        
        return makeTree(preorder, inorder)
