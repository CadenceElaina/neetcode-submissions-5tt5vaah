# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.height = 0

    def subtree_height(self, subtree):
        if not subtree:
            return 0

        l = self.subtree_height(subtree.left)
        r = self.subtree_height(subtree.right)
        return 1 + max(l,r)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # calculate height of left and right subtree.
        # is one larger than other by more than 1?

        if not root: 
            return True;
        
        l = 1+ self.subtree_height(root.left)
        r = 1+ self.subtree_height(root.right)

        # l = 4, r = 2 --> 4 - 2 = 2 -- abs(2) = 2 and 2 > 1 so l is too big
        # l = 2, r = 2 --> 2 - 4 = -2 -- abs(-2) = 2 2 > 1 r too big
        # l = 3, r = 4 --> abs(3-2) -> 1 and 1 > 1 is false
        if abs(l-r) > 1: # measure distance between 2 numbers 
            return False # if current node fails theres no point in checking rest of tree
        
        # current node has passed height check abs(l - r) <= 1
        # is entire left subtree balanced on its own?
        # is entire right subtree balanced on its own?
        return self.isBalanced(root.left) and self.isBalanced(root.right)
    #    if (r > (l+1)) or (l > (r+1)):
   #         return False
   #     else:
     #       return True


#               1
#              / \
#             2   3
#            /     \
#           4       5
# isBalanced(1)
# Node 1 exists so move past if not root
# l and r for Node 1
# subtree_height(root.left) (Node 2) returns 2 (2 and 4)
# subtree_height(root.right) (node 3) -> 2 (3 and 5)
# is Node 1 unbalanced? abs(2 - 2) = 0 and 0 not > 1
# 1 cant see its subtrees and it has to delegate the exact same check down its children

















