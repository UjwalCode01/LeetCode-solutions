class Solution(object):
    def movesToStamp(self, stamp, target):
        m, n = len(stamp), len(target)
        s = list(target)
        res = []
        total_stamped = 0
        visited = [False] * (n - m + 1)

        def can_stamp(start):
            matched = False
            for i in range(m):
                if s[start + i] == '?':
                    continue
                if s[start + i] != stamp[i]:
                    return False
                matched = True
            return matched

        def do_stamp(start):
            newly_stamped = 0
            for i in range(m):
                if s[start + i] != '?':
                    s[start + i] = '?'
                    newly_stamped += 1
            return newly_stamped

        while total_stamped < n:
            stamped_in_round = False
            for i in range(n - m + 1):
                if not visited[i] and can_stamp(i):
                    visited[i] = True
                    newly = do_stamp(i)
                    total_stamped += newly
                    res.append(i)
                    stamped_in_round = True
                    if total_stamped == n:
                        break
            if not stamped_in_round:
                return []

        res.reverse()
        return res