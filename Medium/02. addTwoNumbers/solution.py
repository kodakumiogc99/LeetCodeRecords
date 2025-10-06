class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        stack1 = []
        stack2 = []
        while l1:
            stack1.append(l1.val)
            l1 = l1.next
        while l2:
            stack2.append(l2.val)
            l2 = l2.next

        answer = ListNode(0, None)
        head = answer
        while stack1 or stack2:
            result = head.val
            if stack1:
                result += stack1.pop(0)
            if stack2:
                result += stack2.pop(0)
            head.val = result % 10
            next_node = ListNode(result // 10, None)
            head.next = next_node
            pre = head
            head = head.next
        if head.val == 0:
            pre.next = None
        return answer