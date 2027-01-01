class Node:
    def __init__(self, value: int, next_node: Node | None = None):
        self.value = value
        self.next = next_node


class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    
    def get(self, index: int) -> int:
        if self.head is not None and index < self.size:
            current = self.head
            for _ in range(index):
                current = current.next
            return current.value
        return -1


    def insertHead(self, val: int) -> None:
        new_node = Node(val, self.head)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.head = new_node
        self.size += 1
        

    def insertTail(self, val: int) -> None:
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1


    def remove(self, index: int) -> bool:
        if self.head is not None and index < self.size:
            current = self.head
            if index == 0:
                self.head = current.next
                if self.head is None:
                    self.tail = None
            elif index == self.size - 1:
                for _ in range(index - 2):
                    current = current.next
                    self.tail = current.next
                    self.tail.next = None
            else:
                for _ in range(index - 1):
                    current = current.next
                current.next = current.next.next
            self.size -= 1
            return True
        return False
            

    def getValues(self) -> List[int]:
        lst = []
        current = self.head
        if self.head is not None and self.head != self.tail:
            for _ in range(self.size - 1):
                lst += [current.value]
                current = current.next
            lst += [current.value]
        return lst
