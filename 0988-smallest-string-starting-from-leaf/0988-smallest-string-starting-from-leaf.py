class Solution(object):
    def smallestFromLeaf(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: str
        """
        self.best = None

        def dfs(node, path):
            if not node:
                return

            path.append(chr(ord("a") + node.val))

            if not node.left and not node.right:
                candidate = "".join(reversed(path))
                if self.best is None or candidate < self.best:
                    self.best = candidate
            else:
                dfs(node.left, path)
                dfs(node.right, path)

            path.pop()

        dfs(root, [])
        return self.best or ""