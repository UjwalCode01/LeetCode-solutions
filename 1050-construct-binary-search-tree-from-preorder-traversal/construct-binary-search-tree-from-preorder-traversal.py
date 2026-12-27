class Solution(object):
    def bstFromPreorder(self, preorder):
        """
        :type preorder: List[int]
        :rtype: Optional[TreeNode]
        """
        n = len(preorder)
        self.idx = 0

        def build(bound):
            if self.idx == n or preorder[self.idx] > bound:
                return None

            val = preorder[self.idx]
            self.idx += 1
            node = TreeNode(val)
            node.left = build(val)
            node.right = build(bound)
            return node

        return build(float('inf'))