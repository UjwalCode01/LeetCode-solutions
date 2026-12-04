class Solution(object):
    def beautifulArray(self, n):
        res = [1]
        while len(res) < n:
            odds = [2 * x - 1 for x in res]
            evens = [2 * x for x in res]
            res = odds + evens
        return [x for x in res if x <= n]