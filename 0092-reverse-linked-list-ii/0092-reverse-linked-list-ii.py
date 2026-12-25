# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def reverseBetween(self, head, left, right):
        temp = ListNode(0)
        temp.next = head
        first = temp

        
        for i in range(left - 1):
            first = first.next

        current = first.next

        
        for i in range(right - left):
            next_node = current.next
            current.next = next_node.next
            next_node.next = first.next
            first.next = next_node

        return temp.next
