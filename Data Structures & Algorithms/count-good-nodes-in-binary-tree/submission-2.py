# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(root, maxVal):
            if not root: # Base Case
                return 0
            
            if root.val >= maxVal: # if this node is >= the max value on the path from the root to here then start with 1, if not then start with 0
                res = 1
            else:
                res = 0

            maxVal = max(maxVal, root.val) # gets the max value so far 
            res += dfs(root.left, maxVal) # recurses over both children counting the amount of good nodes
            res += dfs(root.right, maxVal)

            return res
        
        return dfs(root, root.val)
