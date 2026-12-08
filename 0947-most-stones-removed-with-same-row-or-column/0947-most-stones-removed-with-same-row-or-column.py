from collections import defaultdict


class Solution(object):
    def removeStones(self, stones):
        """
        :type stones: List[List[int]]
        :rtype: int
        """
        rows = defaultdict(list)
        cols = defaultdict(list)

        for idx, (r, c) in enumerate(stones):
            rows[r].append(idx)
            cols[c].append(idx)

        visited = set()
        components = 0

        def dfs(start):
            stack = [start]
            visited.add(start)
            while stack:
                curr = stack.pop()
                r, c = stones[curr]
                for nxt in rows[r]:
                    if nxt not in visited:
                        visited.add(nxt)
                        stack.append(nxt)
                for nxt in cols[c]:
                    if nxt not in visited:
                        visited.add(nxt)
                        stack.append(nxt)

        for i in range(len(stones)):
            if i not in visited:
                components += 1
                dfs(i)

        return len(stones) - components