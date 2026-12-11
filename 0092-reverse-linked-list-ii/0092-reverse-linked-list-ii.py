# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        """
        :type head: Optional[ListNode]
        :type left: int
        :type right: int
        :rtype: Optional[ListNode]
        """
        

        if not head or left == right:
            return head
        
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        
        # Move to node before the reverse section
        for _ in range(left - 1):
            prev = prev.next
        
        # Start of reversal
        curr = prev.next
        
        # Reverse from left to right
        for _ in range(right - left):
            next_temp = curr.next
            curr.next = next_temp.next
            next_temp.next = prev.next
            prev.next = next_temp
        
        return dummy.next