from collections import Counter


class Solution(object):
    def threeSumMulti(self, arr, target):
        mod = 10**9 + 7
        count = Counter(arr)
        keys = sorted(count)
        ans = 0

        for i in range(len(keys)):
            x = keys[i]
            rem = target - x
            lo = i
            hi = len(keys) - 1

            while lo <= hi:
                y = keys[lo]
                z = keys[hi]

                if y + z < rem:
                    lo += 1
                elif y + z > rem:
                    hi -= 1
                else:
                    if i < lo < hi:
                        ans += count[x] * count[y] * count[z]
                    elif i == lo < hi:
                        ans += (count[x] * (count[x] - 1) // 2) * count[z]
                    elif i < lo == hi:
                        ans += count[x] * (count[y] * (count[y] - 1) // 2)
                    else:
                        ans += count[x] * (count[x] - 1) * (count[x] - 2) // 6

                    lo += 1
                    hi -= 1

        return ans % mod