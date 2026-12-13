from collections import deque

class Solution(object):
    def deckRevealedIncreasing(self, deck):
        """
        :type deck: List[int]
        :rtype: List[int]
        """
        deck.sort(reverse=True)
        res = deque()
        
        for card in deck:
            if res:
                res.appendleft(res.pop())
            res.appendleft(card)
            
        return list(res)