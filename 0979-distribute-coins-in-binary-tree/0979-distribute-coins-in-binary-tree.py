class Solution(object):
    def distributeCoins(self, root):
        moves = [0]

        def dfs(node):
            if not node:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)
            moves[0] += abs(left) + abs(right)
            return node.val + left + right - 1

        dfs(root)
        return moves[0]