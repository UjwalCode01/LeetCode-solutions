class Solution(object):
    def minFallingPathSum(self, matrix):
        n = len(matrix)
        for r in range(n - 2, -1, -1):
            for c in range(n):
                best = matrix[r + 1][c]
                if c > 0:
                    best = min(best, matrix[r + 1][c - 1])
                if c < n - 1:
                    best = min(best, matrix[r + 1][c + 1])
                matrix[r][c] += best
        return min(matrix[0])