class MinStack:

    def __init__(self):
        self.stack = []
        self.minHeap = []
        self.popHeap = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        heapq.heappush(self.minHeap, val)
        

    def pop(self) -> None:
        if not self.stack:
            return
        popVal = self.stack.pop()
        heapq.heappush(self.popHeap, popVal)
        while (
            self.popHeap 
            and self.minHeap 
            and self.popHeap[0] == self.minHeap[0]
        ):
            heapq.heappop(self.minHeap)
            heapq.heappop(self.popHeap)
        

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]
        return -1
        

    def getMin(self) -> int:
        if self.minHeap:
            return self.minHeap[0]
        return -1
        
