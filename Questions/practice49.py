class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def swapPairs(self, head):
        dummy = ListNode(0, head)
        prev = dummy
        curr = head

        while curr and curr.next:
            next_pair = curr.next.next
            second = curr.next

            #swap
            second.next = curr
            curr.next = next_pair
            prev.next = second

            prev = curr
            curr = next_pair

        return dummy.next

