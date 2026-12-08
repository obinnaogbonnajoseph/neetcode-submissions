class ListNode:
    def __init__(
        self, val: int, next: Optional["ListNode"] = None, prev: Optional["ListNode"] = None
    ) -> None:
        self.val = val
        self.next = next
        self.prev = prev


class Deque:
    def __init__(self):
        self.left = ListNode(-1)
        self.right = ListNode(-1, prev=self.left)
        self.left.next = self.right

    def isEmpty(self) -> bool:
        return self.left.next == self.right

    def append(self, value: int) -> None:
        last_node = self.right.prev
        node = ListNode(value, self.right, last_node)
        self.right.prev = node
        last_node.next = node

    def appendleft(self, value: int) -> None:
        next_node = self.left.next
        node = ListNode(value, next_node, self.left)
        self.left.next = node
        next_node.prev = node

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        val = self.right.prev.val
        cur = self.right.prev
        self.right.prev = cur.prev
        cur.prev.next = self.right
        return val

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        val = self.left.next.val
        cur = self.left.next
        self.left.next = cur.next
        cur.next.prev = self.left
        return val
