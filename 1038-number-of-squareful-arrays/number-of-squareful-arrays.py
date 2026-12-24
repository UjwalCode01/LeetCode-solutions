from collections import Counter, defaultdict


class Solution(object):
    def numSquarefulPerms(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = Counter(nums)
        unique = list(count.keys())

        def is_square(s):
            r = int(s ** 0.5)
            while (r + 1) * (r + 1) <= s:
                r += 1
            while r * r > s:
                r -= 1
            return r * r == s

        adj = defaultdict(list)
        for x in unique:
            for y in unique:
                if is_square(x + y):
                    adj[x].append(y)

        n = len(nums)

        def dfs(prev, remaining):
            if remaining == 0:
                return 1
            total = 0
            for nxt in adj[prev]:
                if count[nxt] > 0:
                    count[nxt] -= 1
                    total += dfs(nxt, remaining - 1)
                    count[nxt] += 1
            return total

        ans = 0
        for start in unique:
            count[start] -= 1
            ans += dfs(start, n - 1)
            count[start] += 1

        return ans