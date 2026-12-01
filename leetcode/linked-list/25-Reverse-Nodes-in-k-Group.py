from typing import Optional

class Solution:
    def reverseKGroup(
        self,
        head: Optional[ListNode],
        k: int
    ) -> Optional[ListNode]:

        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            kth = self.getKth(group_prev, k)

            if not kth:
                break

            group_next = kth.next

            # Reverse current k-group
            prev = group_next
            current = group_prev.next

            while current != group_next:
                temp = current.next
                current.next = prev
                prev = current
                current = temp

            # Reconnect reversed group
            temp = group_prev.next
            group_prev.next = kth
            group_prev = temp

        return dummy.next

    def getKth(self, current, k):
        while current and k > 0:
            current = current.next
            k -= 1

        return current