class Solution(object):
    def pancakeSort(self, arr):
        """
        :type arr: List[int]
        :rtype: List[int]
        """
        res = []
        n = len(arr)
        
        # Place the largest unsorted elements (from n down to 2) into their sorted positions
        for target in range(n, 1, -1):
            # Find the current index of the target element
            idx = arr.index(target)
            
            # If it's already in its final sorted position (idx == target - 1), skip
            if idx == target - 1:
                continue
            
            # Step 1: If not at index 0, flip arr[0...idx] to bring target to the front
            if idx != 0:
                res.append(idx + 1)
                arr[:idx + 1] = arr[:idx + 1][::-1]
            
            # Step 2: Flip arr[0...target - 1] to move target to its final position
            res.append(target)
            arr[:target] = arr[:target][::-1]
            
        return res