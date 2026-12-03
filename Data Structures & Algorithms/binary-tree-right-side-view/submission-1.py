# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []

        def dfs(node, depth):
            if not node:
                return None
            
            if depth == len(res): # if nodes depth is same as the length of the array then it is the far right node as first node visited is always the far right
                res.append(node.val)
            
            dfs(node.right, depth + 1) # recurse right child first
            dfs(node.left, depth + 1)
        
        dfs(root, 0)
        return res
