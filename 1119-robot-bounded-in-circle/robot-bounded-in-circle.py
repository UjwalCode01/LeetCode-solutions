class Solution(object):
    def isRobotBounded(self, instructions):
        """
        :type instructions: str
        :rtype: bool
        """
        x = y = 0
        # 0: North, 1: East, 2: South, 3: West
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d = 0

        for ch in instructions:
            if ch == 'G':
                dx, dy = dirs[d]
                x += dx
                y += dy
            elif ch == 'L':
                d = (d - 1) % 4
            elif ch == 'R':
                d = (d + 1) % 4

        return (x == 0 and y == 0) or d != 0