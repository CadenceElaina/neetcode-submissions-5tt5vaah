# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head) # 0 -> head ... 0->1
        group_prev = dummy

        while True:
            # For each group
            # 1. Look ahead k steps from group_prev to find kth. If there aren't k nodes left, break out of the loop and return dummy.next
            kth = self.getKth(group_prev, k) 
            if not kth:
                break
            
            group_next = kth.next # The node right after the current group

            # 2. Reverse the k nodes in-place between group_prev.next and kth
            # prev starts at group_next so the first node in group is auto connects to the rest
            prev, curr = group_next, group_prev.next
            while curr != group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # 3. Reconnect the reversed group back into the main list and advance group_prev to the end of the newly reversed group
            new_group_tail = group_prev.next
            group_prev.next = kth
            group_prev = new_group_tail
    
        return dummy.next
    

    def getKth(self, curr: ListNode, k: int) -> Optional[ListNode]:
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr

