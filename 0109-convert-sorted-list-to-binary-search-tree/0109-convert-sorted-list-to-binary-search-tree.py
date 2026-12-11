# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        if not head:
            return None
        
        # Helper function to find middle node
        def findMiddle(start: ListNode) -> ListNode:
            prev = None
            slow = fast = start
            while fast and fast.next:
                prev = slow
                slow = slow.next
                fast = fast.next.next
            # Disconnect left half from mid
            if prev:
                prev.next = None
            return slow
        
        # Recursive function
        def convert(start: ListNode) -> Optional[TreeNode]:
            if not start:
                return None
            mid = findMiddle(start)
            root = TreeNode(mid.val)
            if start == mid:  # Only one element
                return root
            root.left = convert(start)
            root.right = convert(mid.next)
            return root
        
        return convert(head)