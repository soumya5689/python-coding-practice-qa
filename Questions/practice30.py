class ListNode:
    def __init__(self, val=0, next=None): 
        self.val = val
        self.next = next
def reorderList(head):
    if not head or not head.next:
        return 
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    prev, curr = None, slow.next
    slow.next = None
    while curr:
        temp = curr.next
        curr.next = prev
        prev = curr
        curr = temp
    
    first, second = head, prev
    while second:
        temp1, temp2 = first.next, second.next
        first.next = second
        second.next = temp1
        first, second = temp1, temp2

def printList(head):
    while head:
        print(head.val, end=" -> ")
        head = head.next
    print("null")
    
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)

print("Original List:")
printList(head)

reorderList(head)

print("Reordered List:")
printList(head)

