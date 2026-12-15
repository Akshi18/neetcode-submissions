class MedianFinder:

    def __init__(self):
        self.minHeap = []
        heapq.heapify(self.minHeap)
        self.maxHeap = []
        heapq.heapify(self.maxHeap)
        

    def addNum(self, num: int) -> None:
        if not self.minHeap:
            heapq.heappush(self.minHeap, num)
            return
        if num > self.minHeap[0]:
            heapq.heappush(self.minHeap, num)
        else:
            heapq.heappush(self.maxHeap, -num)

        dif_len = len(self.minHeap) - len(self.maxHeap)
        if dif_len > 1:
            heapq.heappush(self.maxHeap, -heapq.heappop(self.minHeap))
        elif dif_len < -1:
            heapq.heappush(self.minHeap, -heapq.heappop(self.maxHeap))

    def findMedian(self) -> float:
        if len(self.minHeap) > len(self.maxHeap):
            return float(self.minHeap[0])
        elif len(self.maxHeap) > len(self.minHeap):
            return float(-self.maxHeap[0])
        else:
            return float((self.minHeap[0] - self.maxHeap[0]) / 2)
        
        