class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for point in points:
            dis = (point[0])**2 + (point[1])**2
            heapq.heappush(heap,(-dis, point[0], point[1]))
            while len(heap) > k:
                heapq.heappop(heap)

        return list([sublist[1:] for sublist in heap])



