# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# return height of subtree


class Solution:
    def __init__(self):
        self.max_diameter = 0

    def subtree_height(self, subtree):
        if not subtree:
            return 0
        
        l = self.subtree_height(subtree.left)
        r = self.subtree_height(subtree.right)
        if ((l+r) > self.max_diameter):
            self.max_diameter = (l+r)
        return 1 + max(l, r)

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # farthest bottom left to furthest bottom right
        # find lowest point furthest left
        # find furthest lowest point to the right
        if not root:
            return 0
        
        #copy = root

        # depth is distance 
        # but how to handle 5->3->2->4
        # at 5 depth = 4 oh
        # no ok so 
        height = self.subtree_height(root)
     #   height_l = self.subtree_height(root.left)
      #  height_r = self.subtree_height(root.right)

        return self.max_diameter
        #return max(self.max_diameter, height)
      #  furthest_l = 1 + self.diameterOfBinaryTree(root.left) 
     #   furthest_r = 1 + self.diameterOfBinaryTree(root.right)

       # if no_l:
      #      return furthest_r
      #  if no_r:
      #      return furthest_l
      #  else:
      #      return max(furthest_l , furthest_r ) - 1
#Hint to keep moving forward: Separate the two jobs. Think about having a helper function whose only job is to return the height of a subtree, while updating a separate variable (like self.max_diameter) whenever left_height + right_height beats your current record.


        #if not root.left:
            # we know that there is no left subtree from root
            # meaning furthest distance can only be 
            # bottom left to bottom right or bottom left to top
            # then its always only ever depth?
            # what if you are at the 5 -> 3 -> 2 -> 4 -> 7 -> 8 = 6
            # 5->3->2->1 is no longer the depth so yeah its just return depth here?
          #  return furthest_r
        
        #elif not root.right:
        #    return furthest_l
       # else:
        #    return furthest_l+furthest_r-1
        
        
        # other wise the furthest is going to be depth left subtree + right subtree depth. Subtract 1 from total since depth left includes root and depth right does too.