class Solution(object):
    def minAddToMakeValid(self, s):
        open_needed = 0
        insertions = 0

        for ch in s:
            if ch == "(":
                open_needed += 1
            else:
                if open_needed > 0:
                    open_needed -= 1
                else:
                    insertions += 1

        return insertions + open_needed