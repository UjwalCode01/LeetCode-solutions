from collections import deque

class Solution(object):
    def isEscapePossible(self, blocked, source, target):
        """
        :type blocked: List[List[int]]
        :type source: List[int]
        :type target: List[int]
        :rtype: bool
        """
        if not blocked:
            return True

        blocked_set = set(map(tuple, blocked))
        n = len(blocked)
        limit = n * (n - 1) // 2
        grid_size = 10**6
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(start, finish):
            start_t = tuple(start)
            finish_t = tuple(finish)
            if start_t == finish_t:
                return True

            visited = {start_t}
            q = deque([start_t])

            while q:
                r, c = q.popleft()
                if len(visited) > limit:
                    return True

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    nxt = (nr, nc)
                    if (
                        0 <= nr < grid_size
                        and 0 <= nc < grid_size
                        and nxt not in blocked_set
                        and nxt not in visited
                    ):
                        if nxt == finish_t:
                            return True
                        visited.add(nxt)
                        q.append(nxt)

            return False

        return bfs(source, target) and bfs(target, source)