class Solution(object):
    def threeEqualParts(self, arr):
        total_ones = sum(arr)
        if total_ones % 3 != 0:
            return [-1, -1]
        if total_ones == 0:
            return [0, len(arr) - 1]

        k = total_ones // 3
        first = second = third = -1
        count = 0

        for idx, val in enumerate(arr):
            if val == 1:
                count += 1
                if count == 1:
                    first = idx
                elif count == k + 1:
                    second = idx
                elif count == 2 * k + 1:
                    third = idx

        while third < len(arr):
            if arr[first] != arr[second] or arr[second] != arr[third]:
                return [-1, -1]
            first += 1
            second += 1
            third += 1

        return [first - 1, second]