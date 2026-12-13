from collections import Counter

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]

class Solution(object):
    def largestComponentSize(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def prime_factors(x):
            factors = set()
            d = 2
            while d * d <= x:
                while x % d == 0:
                    factors.add(d)
                    x //= d
                d += 1
            if x > 1:
                factors.add(x)
            return factors

        n = len(nums)
        dsu = DSU(n)
        prime_first_index = {}

        for i, num in enumerate(nums):
            for p in prime_factors(num):
                if p in prime_first_index:
                    dsu.union(prime_first_index[p], i)
                else:
                    prime_first_index[p] = i

        counts = Counter(dsu.find(i) for i in range(n))
        return max(counts.values())