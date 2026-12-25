from collections import defaultdict


class Solution(object):
    def gridIllumination(self, n, lamps, queries):
        """
        :type n: int
        :type lamps: List[List[int]]
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        active_lamps = set()
        rows = defaultdict(int)
        cols = defaultdict(int)
        diags = defaultdict(int)
        anti_diags = defaultdict(int)

        for r, c in lamps:
            if (r, c) not in active_lamps:
                active_lamps.add((r, c))
                rows[r] += 1
                cols[c] += 1
                diags[r - c] += 1
                anti_diags[r + c] += 1

        ans = []
        for qr, qc in queries:
            if (
                rows[qr] > 0
                or cols[qc] > 0
                or diags[qr - qc] > 0
                or anti_diags[qr + qc] > 0
            ):
                ans.append(1)
            else:
                ans.append(0)

            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    nr, nc = qr + dr, qc + dc
                    if 0 <= nr < n and 0 <= nc < n and (nr, nc) in active_lamps:
                        active_lamps.remove((nr, nc))
                        rows[nr] -= 1
                        cols[nc] -= 1
                        diags[nr - nc] -= 1
                        anti_diags[nr + nc] -= 1

        return ans