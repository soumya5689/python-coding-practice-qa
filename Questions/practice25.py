class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

def merge_two_list(l1, l2):
    dummy = ListNode()
    current = dummy

    while l1 and l2:
        if l1.val < l2.val:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next

    current.next = l1 or l2

    return dummy.next


l1 = ListNode(1)
l1.next = ListNode(3)
l1.next.next = ListNode(5)

# list2: 2 → 4 → 6
l2 = ListNode(2)
l2.next = ListNode(4)
l2.next.next = ListNode(6)


merged_head = merge_two_list(l1,l2)

current = merged_head

while current:
    print(head.val, end=" -> " if head.next else "\n")
    head = head.next
    


