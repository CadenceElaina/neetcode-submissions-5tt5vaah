# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
max_d_l = 0
max_d_r = 0

def advance_l(root):
    if not root:
        return None
    
    max_d_l += 1
    if root.left is not None or root.right is not None:
        advance_l(root.left)
        advance_l(root.right)


def advance_r(root):
    if not root:
        return None
    
    max_d_r += 1
    if root.left is not None or root.right is not None:
        advance_r(root.left)
        advance_r(root.right)

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Recursively travel left and right subtrees
        # increment count each iteration

        if not root:
            return 0
        

        max_l = 1 + self.maxDepth(root.left)
        max_r =  1 + self.maxDepth(root.right)

        return max(max_l, max_r)