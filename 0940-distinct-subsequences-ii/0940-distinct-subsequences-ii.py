class Solution(object):
    def distinctSubseqII(self, s):
        mod = 10**9 + 7
        end_with = [0] * 26
        total = 0

        for ch in s:
            idx = ord(ch) - ord("a")
            new_count = (total + 1) % mod
            total = (total + new_count - end_with[idx]) % mod
            end_with[idx] = new_count

        return total