# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        # Map each value to its index in inorder for O(1) lookup
        inorder_map = {val: idx for idx, val in enumerate(inorder)}
        
        # Pointer to track root index in postorder (start from the end)
        self.post_idx = len(postorder) - 1
        
        def arrayToTree(left: int, right: int) -> Optional[TreeNode]:
            # Base case: no elements to construct subtree
            if left > right:
                return None
            
            # Pick current root from postorder
            root_val = postorder[self.post_idx]
            self.post_idx -= 1
            root = TreeNode(root_val)
            
            # Build right subtree first (since postorder processes right before left)
            root.right = arrayToTree(inorder_map[root_val] + 1, right)
            root.left = arrayToTree(left, inorder_map[root_val] - 1)
            
            return root
        
        return arrayToTree(0, len(inorder) - 1)