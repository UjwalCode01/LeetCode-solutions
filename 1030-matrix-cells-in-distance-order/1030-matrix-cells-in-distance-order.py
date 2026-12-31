class Solution(object):
    def allCellsDistOrder(self, rows, cols, rCenter, cCenter):
        # Generate all cell coordinates
        cells = [[r, c] for r in range(rows) for c in range(cols)]
        
        # Sort by Manhattan distance from (rCenter, cCenter)
        cells.sort(key=lambda x: abs(x[0] - rCenter) + abs(x[1] - cCenter))
        
        return cells