from collections import deque

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def isCompleteTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        if not root:
            return True

        queue = deque([root])
        seen_none = False

        while queue:
            node = queue.popleft()

            if node is None:
                seen_none = True
            else:
                if seen_none:
                    return False
                queue.append(node.left)
                queue.append(node.right)

        return True