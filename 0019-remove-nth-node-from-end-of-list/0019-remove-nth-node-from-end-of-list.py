# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        count = 0
        temp = head

        while temp:
            count += 1
            temp = temp.next

        if count == n:
            return head.next

        x = head

        for i in range(count - n - 1):
            x = x.next

        x.next = x.next.next

        return head