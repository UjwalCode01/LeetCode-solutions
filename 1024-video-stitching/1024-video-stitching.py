class Solution(object):
    def videoStitching(self, clips, time):
        """
        :type clips: List[List[int]]
        :type time: int
        :rtype: int
        """
        max_reach = [0] * (time + 1)
        for start, end in clips:
            if start <= time:
                if end > max_reach[start]:
                    max_reach[start] = end

        clips_used = 0
        curr_end = 0
        farthest = 0

        for i in range(time):
            if max_reach[i] > farthest:
                farthest = max_reach[i]

            if i == curr_end:
                if farthest <= curr_end:
                    return -1
                clips_used += 1
                curr_end = farthest
                if curr_end >= time:
                    break

        return clips_used