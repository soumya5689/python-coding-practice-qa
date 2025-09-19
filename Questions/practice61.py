class Solution:
    def rotateRight(self, head, k):
        if not head or k == 0:
            return head
        

        length = 1
        temp = head
        while temp.next:
            length +=1
            temp = temp.next
        
        temp.next = head
        k = k % length
        k = length - (k % length)

        while k > 0:
            temp = temp.next
            k -= 1
            head = temp.next
        temp.next = None

        return head