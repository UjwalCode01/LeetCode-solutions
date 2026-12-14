class Solution(object):
    def minDeletionSize(self, strs):
        """
        :type strs: List[str]
        :rtype: int
        """
        n = len(strs)
        if n <= 1:
            return 0
        m = len(strs[0])

        resolved = [False] * (n - 1)
        deletions = 0

        for col in range(m):
            if all(resolved):
                break

            # Check if this column forces a violation on any unresolved adjacent pair
            bad_col = False
            for i in range(n - 1):
                if not resolved[i] and strs[i][col] > strs[i + 1][col]:
                    bad_col = True
                    break

            if bad_col:
                deletions += 1
            else:
                # Lock in pairs that become strictly ordered at this column
                for i in range(n - 1):
                    if not resolved[i] and strs[i][col] < strs[i + 1][col]:
                        resolved[i] = True

        return deletions