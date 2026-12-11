class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return None
        
        def dfs(node):
            if not node or not node.left:
                return
            
            # Connect left → right
            node.left.next = node.right
            
            # Connect right → next.left (if next exists)
            if node.next:
                node.right.next = node.next.left
            
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return root