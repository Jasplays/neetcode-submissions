class DynamicArray:
    
    def __init__(self, capacity: int):
        capacity_lst = [None] * capacity
        self.capacity = capacity_lst
        self.size = 0
        self.lencapacity = capacity


    def get(self, i: int) -> int:
        return self.capacity[i]

    def set(self, i: int, n: int) -> None:
        self.capacity[i] = n

    def pushback(self, n: int) -> None:
        lst = self.capacity
        if self.size == len(lst):
            self.resize()
        lst[self.size] = n
        self.size += 1

    def popback(self) -> int:
        self.size -= 1
        return self.capacity[self.size]

    def resize(self) -> None:
        length = len(self.capacity)
        self.capacity += [None] * length
        self.lencapacity += length


    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.lencapacity