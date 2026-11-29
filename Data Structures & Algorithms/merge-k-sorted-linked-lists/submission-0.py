# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:      
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists)==0:
            return None
        
        while len(lists) > 1:
            mergedLists = []

            for i in range(0, len(lists), 2): # using pairs increment by 2
                l1 = lists[i]
                l2 = lists[i+1] if (i+1) < len(lists) else None 
                mergedLists.append(self.mergeList(l1, l2))
            lists = mergedLists
        return lists[0]

    
    def mergeList(self, l1, l2):
        dummy = ListNode()
        tail = dummy

        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        if l1:
            tail.next = l1
        if l2:
            tail.next = l2
        return dummy.next
    
    
        #    def merge_two_ll(self, ll1: list[ListNode], ll2: list[ListNode]) -> list[ListNode]:
      #  h1 = ll1
       # h2 = ll2
      #  res = ListNode(0, None)

      #  while h1 is not None or h2 is not None:


             # [1,2,4] [1,3,5]
            # 1 > 1? -> res = [1] -> [1] -> [2]  
            # 2 > 3 ? -> res = [1] -> [1] -> [2] -> [3] -> [4]
            # 4 > 5 ? -> res = [1] -> [1] -> [2] -> [3] -> [4] -> [5]
         #   if h1.val > h2.val:
         #       res.val = h2.val
        #        res.next = h1.val
        #    else:
         #       if h1 and h2:
         #           res.val = h1.val
          #          res.next = h2.val
          #          res = h1.next # add left most value from l1 and l2 then move res forward the next l1 val             
            
          #  h1 = h1.next
          #  h2 = h2.next       