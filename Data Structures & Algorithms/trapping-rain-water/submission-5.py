class Solution:
    def trap(self, height: List[int]) -> int:
        maxHeap = []

        for i, h in enumerate(height):
            heapq.heappush(maxHeap, (-h, i))

        _, l = heapq.heappop(maxHeap)
        r = l

        total = 0
        while maxHeap:
            _, newIdx = heapq.heappop(maxHeap)

            if newIdx <= r and newIdx >= l:
                continue

            if newIdx > r:
                for i in range(r + 1, newIdx):
                    total += height[newIdx] - height[i]
                r = newIdx
            else:
                for i in range(newIdx + 1, l):
                    total += height[newIdx] - height[i]
                l = newIdx
        return total

