class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return None
        
        # Start with root
        curr = root
        
        while curr:
            dummy = Node(0)   # dummy head for next level
            tail = dummy      # tail pointer to build next level
            
            # Traverse current level
            while curr:
                if curr.left:
                    tail.next = curr.left
                    tail = tail.next
                if curr.right:
                    tail.next = curr.right
                    tail = tail.next
                curr = curr.next  # move horizontally
            
            # Move to next level
            curr = dummy.next
        
        return root