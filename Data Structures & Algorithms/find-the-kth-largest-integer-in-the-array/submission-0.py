import heapq
class Solution:
    def kthLargestNumber(self, nums: List[str], k: int) -> str:
        heap = []

        for string in nums:
            num = int(string)
            heapq.heappush(heap, -num)
        for _ in range(k-1):
            heapq.heappop(heap)
        return str(-heap[0])
