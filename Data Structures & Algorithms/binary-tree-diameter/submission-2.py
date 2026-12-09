# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0 # global longest path in edges 

        def dfs(node): # Returns the height of nodes subtree (number of nodes on the longest path from node down to its deepest leaf (node with no kids))
            if not node: # Base Case: empty subtree so 0 height
                return 0
            
            # get both children heights before handling the node
            left = dfs(node.left)
            right = dfs(node.right)
            
            # longest path bends at this node so down the left + down the right, so left + back is the path length in edges
            self.diameter = max(self.diameter, left + right)

            return max(left, right) + 1 # Hand parent on direction only (the deeper path) + 1 to count for the node itself
        
        dfs(root)
        return self.diameter

