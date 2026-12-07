# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
import copy

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # dfs로 각각 찾아서 거쳤던 노드 비교
        visited = []
        def dfs(node: 'TreeNode', target: int) -> bool:
            visited.append(node)
            # return 조건
            if node.val == target:
                return True

            # 다음 노드
            if node.left != None:
                r = dfs(node.left, target)
                if r == True:
                    return r
            if node.right != None:
                r = dfs(node.right, target)
                if r == True:
                    return r
            visited.pop()

        dfs(root, p.val)
        a = copy.deepcopy(visited)

        visited = []
        dfs(root, q.val)
        b = copy.deepcopy(visited)

        l = min(len(a), len(b)) -1
        for i in range(l, -1, -1):
            if a[i].val == b[i].val:
                return a[i]
        
        return a[0]
