# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.balanced = True
    def subtree_height(self, subtree):
        if not subtree:
            return 0
        
        l =  self.subtree_height(subtree.left)
        r =  self.subtree_height(subtree.right)

        if abs(l - r) > 1:
            self.balanced = False

        return 1+max(l,r)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.subtree_height(root)
        
        return self.balanced

        
        #self.isBalanced(root.left)
        #self.isBalanced(root.right)