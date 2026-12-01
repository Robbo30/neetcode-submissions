# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        def dfs(node, depth): 
            if not node: # Base Case
                return 0
            
            if len(res) == depth: # if its the first time visiting this depth we make a new index in res to store the nodes in 
                res.append([])
            
            res[depth].append(node.val) # add the current nodes value into the list for its respective depth
            dfs(node.left, depth + 1) # then recurse over the left and right children and increase depth by 1 each time
            dfs(node.right, depth + 1)
        
        dfs(root, 0) # start traversal from top root and depth 0
        return res