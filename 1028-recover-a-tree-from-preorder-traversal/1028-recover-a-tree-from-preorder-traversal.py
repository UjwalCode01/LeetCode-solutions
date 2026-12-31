# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def recoverFromPreorder(self, traversal):
        stack = []
        i = 0
        n = len(traversal)

        while i < n:
            # Count dashes -> depth
            depth = 0
            while i < n and traversal[i] == '-':
                depth += 1
                i += 1

            # Parse node value (handles multi-digit numbers)
            val = 0
            while i < n and traversal[i].isdigit():
                val = val * 10 + int(traversal[i])
                i += 1

            node = TreeNode(val)

            # Backtrack to the exact parent depth
            while len(stack) > depth:
                stack.pop()

            # Attach to parent (left first, then right)
            if stack:
                parent = stack[-1]
                if parent.left is None:
                    parent.left = node
                else:
                    parent.right = node

            stack.append(node)

        return stack[0] if stack else None