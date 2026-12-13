class Solution(object):
    def mergeNodes(self, head):
        dummy = ListNode(0)
        current = dummy
        total = 0

        node = head.next

        while node:
            if node.val == 0:
                current.next = ListNode(total)
                current = current.next
                total = 0
            else:
                total += node.val

            node = node.next

        return dummy.next