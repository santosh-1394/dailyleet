# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def pairSum(self, head):
        val = []

        first = head

        while first:
            val.append(first.val)
            first = first.next

        left = 0
        right = len(val) - 1

        max_sum = 0

        while left < right:
            twin_sum = val[left] + val[right]

            max_sum = max(max_sum, twin_sum)

            left += 1
            right -= 1

        return max_sum