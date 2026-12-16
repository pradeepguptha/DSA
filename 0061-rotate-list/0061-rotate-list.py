# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head, k):
        if not head or not head.next:
            return head

        temp = head
        count = 1

        while temp.next:
            count += 1
            temp = temp.next

        k = k % count

        if k == 0:
            return head

        temp.next = head

        steps = count - k

        temp = head

        for i in range(steps - 1):
            temp = temp.next

        newHead = temp.next
        temp.next = None

        return newHead