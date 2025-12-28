from __future__ import annotations


class Node:
    def __init__(self, data=None):
        self.data = data
        self.next: Node | None = None


class LinkedList:
    def __init__(self):
        self.head: Node | None = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Попереднього вузла не існує.")
            return
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def delete_node(self, key: int):
        cur = self.head
        if cur and cur.data == key:
            self.head = cur.next
            return

        prev = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next

        if cur is None:
            return

        prev.next = cur.next

    def search_element(self, data: int) -> Node | None:
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

    def to_list(self) -> list:
        res = []
        cur = self.head
        while cur:
            res.append(cur.data)
            cur = cur.next
        return res

    def reverse(self) -> None:
        # Реверсує список, змінюючи посилання між вузлами
        prev = None
        cur = self.head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev

    def sort(self) -> None:
        # Сортує список за зростанням (merge sort)
        self.head = self._merge_sort(self.head)

    def _merge_sort(self, head: Node | None) -> Node | None:
        if head is None or head.next is None:
            return head

        left, right = self._split(head)
        left = self._merge_sort(left)
        right = self._merge_sort(right)
        return self._merge(left, right)

    def _split(self, head: Node) -> tuple[Node, Node]:
        # Розбиваємо список навпіл (slow/fast pointers)
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        mid = slow.next
        slow.next = None
        return head, mid

    def _merge(self, a: Node | None, b: Node | None) -> Node | None:
        # Злиття двох відсортованих ланцюжків
        dummy = Node(0)
        tail = dummy

        while a and b:
            if a.data <= b.data:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next

        tail.next = a if a else b
        return dummy.next


def merge_sorted_lists(a: LinkedList, b: LinkedList) -> LinkedList:
    # Об’єднує два відсортовані LinkedList в один відсортований LinkedList
    res = LinkedList()

    dummy = Node(0)
    tail = dummy

    p1 = a.head
    p2 = b.head

    while p1 and p2:
        if p1.data <= p2.data:
            tail.next = p1
            p1 = p1.next
        else:
            tail.next = p2
            p2 = p2.next
        tail = tail.next

    tail.next = p1 if p1 else p2
    res.head = dummy.next
    return res


if __name__ == "__main__":
    def show(title: str) -> None:
        print("=" * 60)
        print(title)
        print("-" * 60)

    # Тест 1: реверс
    l1 = LinkedList()
    for x in [12, 3, 19, 7, 1]:
        l1.insert_at_end(x)

    show("Тест 1 — Реверсування списку")
    print(f"До:    {l1.to_list()}")
    l1.reverse()
    print(f"Після: {l1.to_list()}")

    # Тест 2: сортування
    l2 = LinkedList()
    for x in [8, 2, 14, 5, 9, 1]:
        l2.insert_at_end(x)

    show("Тест 2 — Сортування списку (merge sort)")
    print(f"До:    {l2.to_list()}")
    l2.sort()
    print(f"Після: {l2.to_list()}")

    # Тест 3: злиття
    a = LinkedList()
    for x in [1, 4, 10, 11]:
        a.insert_at_end(x)

    b = LinkedList()
    for x in [2, 3, 7, 12, 13]:
        b.insert_at_end(x)

    show("Тест 3 — Злиття двох відсортованих списків")
    print(f"A:     {a.to_list()}")
    print(f"B:     {b.to_list()}")
    merged = merge_sorted_lists(a, b)
    print(f"Разом: {merged.to_list()}")