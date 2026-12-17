class Solution(object):
    def minCameraCover(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.cameras = 0
        
        # States:
        # 0 -> Not covered (needs a camera from its parent)
        # 1 -> Covered (no camera here, monitored by a child)
        # 2 -> Has a camera
        def dfs(node):
            if not node:
                return 1  # Null nodes are treated as already covered
            
            left = dfs(node.left)
            right = dfs(node.right)
            
            # If either child is not covered, we MUST place a camera here
            if left == 0 or right == 0:
                self.cameras += 1
                return 2
            
            # If either child has a camera, this node is now covered
            if left == 2 or right == 2:
                return 1
            
            # Both children are covered (state 1), so this node is not covered
            return 0
        
        # If the root itself ends up not covered, place a camera on the root
        if dfs(root) == 0:
            self.cameras += 1
            
        return self.cameras