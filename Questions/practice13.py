class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def delete_node(head, value):
    # If the head node itself needs to be deleted
    if head and head.val == value:
        return head.next

    current = head
    while current and current.next:
        if current.next.val == value:
            current.next = current.next.next  # Skip the node with the given value
            return head
        current = current.next
    return head

def print_linked_list(head):
    current = head
    while current:
        print(current.val)
        current = current.next

# Creating the linked list: 1 -> 2 -> 3 -> 4 -> 5
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)

# Deleting node with value 3
head = delete_node(head, 3)

# Output the updated linked list
print_linked_list(head)

