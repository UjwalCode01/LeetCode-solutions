class Solution(object):
    def uniquePathsIII(self, grid):
        rows, cols = len(grid), len(grid[0])
        start_r = start_c = 0
        empty_squares = 0

        for r in range(rows):
            for c in range(cols):
                val = grid[r][c]
                if val == 1:
                    start_r, start_c = r, c
                elif val == 0:
                    empty_squares += 1

        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        def dfs(r, c, remain):
            if grid[r][c] == 2:
                return 1 if remain == 0 else 0

            original = grid[r][c]
            grid[r][c] = -1
            paths = 0

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != -1:
                    next_remain = remain - 1 if grid[nr][nc] == 0 else remain
                    paths += dfs(nr, nc, next_remain)

            grid[r][c] = original
            return paths

        return dfs(start_r, start_c, empty_squares)