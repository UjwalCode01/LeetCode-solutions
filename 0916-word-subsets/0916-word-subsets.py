from collections import Counter


class Solution(object):
    def wordSubsets(self, words1, words2):
        max_req = {}
        for b in words2:
            for ch, cnt in Counter(b).items():
                if cnt > max_req.get(ch, 0):
                    max_req[ch] = cnt

        result = []
        for a in words1:
            cnt_a = Counter(a)
            if all(cnt_a[ch] >= req for ch, req in max_req.items()):
                result.append(a)

        return result