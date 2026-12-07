class Solution(object):
    def shortestSuperstring(self, words):
        """
        :type words: List[str]
        :rtype: str
        """
        n = len(words)
        if n == 1:
            return words[0]

        # overlap[u][v] = max length of suffix of words[u] == prefix of words[v]
        overlap = [[0] * n for _ in range(n)]
        for u in range(n):
            for v in range(n):
                if u == v:
                    continue
                max_k = min(len(words[u]), len(words[v]))
                for k in range(max_k, 0, -1):
                    if words[u].endswith(words[v][:k]):
                        overlap[u][v] = k
                        break

        INF = float("inf")
        full_mask = (1 << n) - 1
        dp = [[INF] * n for _ in range(1 << n)]
        parent = [[-1] * n for _ in range(1 << n)]

        # Base cases: starting with a single word
        for i in range(n):
            dp[1 << i][i] = len(words[i])

        # Bitmask DP transitions
        for mask in range(1, 1 << n):
            for last in range(n):
                if not (mask & (1 << last)) or dp[mask][last] == INF:
                    continue

                for nxt in range(n):
                    if mask & (1 << nxt):
                        continue
                    new_mask = mask | (1 << nxt)
                    added = len(words[nxt]) - overlap[last][nxt]
                    cand_len = dp[mask][last] + added
                    if cand_len < dp[new_mask][nxt]:
                        dp[new_mask][nxt] = cand_len
                        parent[new_mask][nxt] = last

        # Find best ending word for the full mask
        best_last = min(range(n), key=lambda i: dp[full_mask][i])

        # Reconstruct order of word indices
        order = []
        curr_mask = full_mask
        curr = best_last
        while curr != -1:
            order.append(curr)
            prev = parent[curr_mask][curr]
            curr_mask ^= (1 << curr)
            curr = prev
        order.reverse()

        # Build the final superstring
        res = [words[order[0]]]
        for idx in range(1, len(order)):
            u, v = order[idx - 1], order[idx]
            res.append(words[v][overlap[u][v]:])

        return "".join(res)