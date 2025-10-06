class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        p = l1
        q = l2
        head = ListNode(0)
        pointer = head
        while p or q or carry:
            x = p.val if p else 0
            y = q.val if q else 0
            total = x + y + carry
            pointer.val = total % 10
            carry = total // 10
            
            if p:
                p = p.next
            if q:
                q = q.next
            if p or q or carry:
                temp = ListNode(0)
                pointer.next = temp
                pointer = temp
            
        return head
            