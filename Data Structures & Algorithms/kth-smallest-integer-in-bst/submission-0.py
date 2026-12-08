# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = k
        res = root.val

        def dfs(root):
            nonlocal count, res
            if not root: # Base Case
                return
            
            # go left and see if count == 0
            dfs(root.left)
            if count == 0:
                return # means we have found answer so return early
            
            count -= 1 # if didnt find answer decrement count again then look
            if count == 0:
                res = root.val
                return

            # if still havent found then go right
            dfs(root.right)
        
        dfs(root)
        return res
        