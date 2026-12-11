class Solution(object):
    def generateTrees(self, n):
        """
        :type n: int
        :rtype: List[Optional[TreeNode]]
        """
        def generate(start, end):
            if start > end:
                return [None]
            
            all_trees = []
            for i in range(start, end + 1):
                left_trees = generate(start, i - 1)
                right_trees = generate(i + 1, end)
                
                for left in left_trees:
                    for right in right_trees:
                        node = TreeNode(i)
                        node.left = left
                        node.right = right
                        all_trees.append(node)
            
            return all_trees
        
        return generate(1, n) if n > 0 else []