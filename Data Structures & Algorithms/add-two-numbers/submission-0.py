# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur = l1
        cur1 = l2

        res = 0
        # l1=3214 l2=1999 --->  9991 + 4124 = 14115
        # 3+1 = 4 last digit sum = 4
        # 2+9 = 11 > 1 digit so 4 + 11 = 15 
        # prior digit is now 1 (index 2)
        # 1+9 = 10 > 1 digit so 1 + 10 = 11 -> 115 prior = index 3 =1
        # 4+9 = 13 > 1 giti so 1 + 13  =14 -> 
        # track carry int (0 or 1) at each step
        # total = val1 + val2 + carry

        total = 0
        carry = 0
        col_sum = 0
        res = ListNode(0)
        tail = res # res, tail -> [0 | next: None] 

        while cur or cur1 or carry:
            val1 = 0
            val2 = 0
            
            if cur != None:
                val1 = cur.val
                cur = cur.next
            if cur1 !=None:
                val2 = cur1.val
                cur1 = cur1.next
            col_sum = val1+val2+ carry
            carry = val1+val2+carry
            col_sum = col_sum % 10
            carry = carry // 10

            tail.next = ListNode(col_sum)
            tail = tail.next
        
        return res.next