# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        
        
        l1_reverse = l1
        l2_reverse = l2

        dummy = res = ListNode(0) 
        carry_over = 0 

        while l1_reverse and l2_reverse:
            
            sum_ = l1_reverse.val + l2_reverse.val + carry_over
            if sum_ > 9:
                carry_over = sum_ // 10
                sum_ = sum_ % 10
            else:
                carry_over = 0

            dummy.next = ListNode(sum_)

            l1_reverse = l1_reverse.next
            l2_reverse = l2_reverse.next
            dummy = dummy.next

        while l1_reverse or l2_reverse or carry_over:
            val1 = l1_reverse.val if l1_reverse else 0
            val2 = l2_reverse.val if l2_reverse else 0

            sum_ = val1 + val2 + carry_over
            carry_over = sum_ // 10
            digit = sum_ % 10

            dummy.next = ListNode(digit)
            dummy = dummy.next

            if l1_reverse:
                l1_reverse = l1_reverse.next
            if l2_reverse:
                l2_reverse = l2_reverse.next
        
            
        return res.next















