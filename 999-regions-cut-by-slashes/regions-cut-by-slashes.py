class Solution(object):
    def regionsBySlashes(self, grid):
        """
        :type grid: List[str]
        :rtype: int
        """
        n = len(grid)
        size = 3 * n
        board = [[0] * size for _ in range(size)]

        for r in range(n):
            for c in range(n):
                ch = grid[r][c]
                br, bc = 3 * r, 3 * c
                if ch == '/':
                    board[br][bc + 2] = 1
                    board[br + 1][bc + 1] = 1
                    board[br + 2][bc] = 1
                elif ch == '\\':
                    board[br][bc] = 1
                    board[br + 1][bc + 1] = 1
                    board[br + 2][bc + 2] = 1

        def dfs(r, c):
            stack = [(r, c)]
            board[r][c] = 1  # mark visited
            while stack:
                cr, cc = stack.pop()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < size and 0 <= nc < size and board[nr][nc] == 0:
                        board[nr][nc] = 1
                        stack.append((nr, nc))

        regions = 0
        for r in range(size):
            for c in range(size):
                if board[r][c] == 0:
                    dfs(r, c)
                    regions += 1

        return regions