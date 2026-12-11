class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverse(start, end):
            prev = end
            while start != end:
                temp = start.next
                start.next = prev
                prev = start
                start = temp
            return prev
        
        dummy = ListNode(0)
        dummy.next = head
        groupPrev = dummy
        
        while True:
            kth = groupPrev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            
            groupNext = kth.next
            start = groupPrev.next
            
            groupPrev.next = reverse(start, groupNext)
            groupPrev = start