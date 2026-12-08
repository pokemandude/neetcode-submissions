class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.length = 0
        self.arr = [None] * self.capacity

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i]=n
        if self.length <= i:
                self.length = i+1

    def pushback(self, n: int) -> None:
        if self.length >= self.capacity:
            self.resize()
        self.arr[self.length]=n
        self.length+=1


    def popback(self) -> int:
        temp = self.arr[self.length-1]
        self.arr[self.length-1] = 0
        self.length-=1
        return temp

    def resize(self) -> None:
        self.capacity = 2*self.capacity
        temparr = [None]*self.capacity
        for i in range(0,self.length):
            temparr[i]=self.arr[i]
        self.arr=temparr


    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity
