class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next



class Solution:
    def removeNthfromEnd(self, head, n):
        fast = head
        for i in range(n):
            fast = fast.next
        
        if not fast:
            return head.next
        
        slow = head
        while not fast.next:
            fast = fast.next
            slow = slow.next
        
        slow.next = slow.next.next
        return head
    

