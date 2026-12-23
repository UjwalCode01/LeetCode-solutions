from collections import deque


# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isCousins(self, root, x, y):
        """
        :type root: Optional[TreeNode]
        :type x: int
        :type y: int
        :rtype: bool
        """
        if not root:
            return False

        queue = deque([root])

        while queue:
            level_size = len(queue)
            parent_x = None
            parent_y = None

            for _ in range(level_size):
                node = queue.popleft()

                for child in (node.left, node.right):
                    if not child:
                        continue
                    if child.val == x:
                        parent_x = node
                    elif child.val == y:
                        parent_y = node
                    queue.append(child)

            if parent_x is not None or parent_y is not None:
                return (
                    parent_x is not None
                    and parent_y is not None
                    and parent_x is not parent_y
                )

        return False