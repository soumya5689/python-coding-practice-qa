class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val   # Node value
        self.next = next # Pointer to the next node


class Solution:
    def mergeTwoLists(self, list1, list2):
        root = ListNode(0)
        prev = root 

        while list1 and list2:
            if list1.val <= list2.val:
                prev.next = list1
                list1 = list1.next
            else:
                prev.next = list2
                list2 = list2.next
            prev = prev.next
        prev.next = list1 if list1 is not None else list2
        
        return root.next