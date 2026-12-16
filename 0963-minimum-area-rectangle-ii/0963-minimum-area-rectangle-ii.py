import math
from collections import defaultdict


class Solution(object):
    def minAreaFreeRect(self, points):
        n = len(points)
        # Map (sum_x, sum_y, dist_sq) -> list of pairs (i, j)
        groups = defaultdict(list)

        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dx = x1 - x2
                dy = y1 - y2
                dist_sq = dx * dx + dy * dy
                key = (x1 + x2, y1 + y2, dist_sq)
                groups[key].append((i, j))

        min_area = float("inf")

        for pairs in groups.values():
            m = len(pairs)
            for idx1 in range(m):
                i, j = pairs[idx1]
                x1, y1 = points[i]
                for idx2 in range(idx1 + 1, m):
                    k, l = pairs[idx2]
                    # Ensure 4 distinct points
                    if len({i, j, k, l}) < 4:
                        continue

                    x3, y3 = points[k]
                    x4, y4 = points[l]

                    # Side 1: distance from point i to point k
                    side1 = math.hypot(x1 - x3, y1 - y3)
                    # Side 2: distance from point i to point l
                    side2 = math.hypot(x1 - x4, y1 - y4)

                    area = side1 * side2
                    if area < min_area:
                        min_area = area

        return 0.0 if min_area == float("inf") else min_area