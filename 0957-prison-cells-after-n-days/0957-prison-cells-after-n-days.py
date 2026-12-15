class Solution(object):
    def prisonAfterNDays(self, cells, n):
        """
        :type cells: List[int]
        :type n: int
        :rtype: List[int]
        """
        def next_day(state):
            res = [0] * 8
            for i in range(1, 7):
                res[i] = 1 if state[i - 1] == state[i + 1] else 0
            return tuple(res)

        seen = {}
        history = []
        curr = tuple(cells)
        day = 0

        while n > 0:
            if curr in seen:
                cycle_start = seen[curr]
                cycle_len = day - cycle_start
                return list(history[cycle_start + (n % cycle_len)])

            seen[curr] = day
            history.append(curr)
            curr = next_day(curr)
            n -= 1
            day += 1

        return list(curr)