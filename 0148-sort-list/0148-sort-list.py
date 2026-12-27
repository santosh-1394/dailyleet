# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def sortList(self, head):
        
        if not head or not head.next:
            return head

        mid = self.Mid(head)

        left = self.sortList(head)
        right = self.sortList(mid)

        return self.merge(left, right)

    def Mid(self, head):
        slow = head
        fast = head
        first = None

        while fast and fast.next:
            first = slow
            slow = slow.next
            fast = fast.next.next

        first.next = None

        return slow

    def merge(self, list1, list2):
        temp = ListNode(0)
        last = temp

        while list1 and list2:
            if list1.val <= list2.val:
                last.next = list1
                list1 = list1.next
            else:
                last.next = list2
                list2 = list2.next

            last = last.next

        if list1:
            last.next = list1
        else:
            last.next = list2

        return temp.next

        