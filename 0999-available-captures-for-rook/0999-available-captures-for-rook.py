class Solution(object):
    def numRookCaptures(self, board):
        """
        :type board: List[List[str]]
        :rtype: int
        """
        rows, cols = len(board), len(board[0])
        r0 = c0 = -1

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'R':
                    r0, c0 = r, c
                    break
            if r0 != -1:
                break

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        captures = 0

        for dr, dc in directions:
            r, c = r0 + dr, c0 + dc
            while 0 <= r < rows and 0 <= c < cols:
                cell = board[r][c]
                if cell == 'p':
                    captures += 1
                    break
                if cell == 'B':
                    break
                r += dr
                c += dc

        return captures