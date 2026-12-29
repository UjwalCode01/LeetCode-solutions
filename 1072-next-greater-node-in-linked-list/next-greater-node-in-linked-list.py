# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def nextLargerNodes(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: List[int]
        """
        vals = []
        while head:
            vals.append(head.val)
            head = head.next

        ans = [0] * len(vals)
        stack = []  # indices with unresolved next greater node

        for i, val in enumerate(vals):
            while stack and vals[stack[-1]] < val:
                ans[stack.pop()] = val
            stack.append(i)

        return ans