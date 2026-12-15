class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        heap = [(-v, k) for k, v in Counter(tasks).items()]
        heapq.heapify(heap)
        current, intervals, size = [], 0, 0
        
        while heap:
            count, task = heapq.heappop(heap)
            intervals += 1
            size += 1

            if count+1 != 0:
                current.append((count+1, task))
            if not heap or size == n+1:
                if not current and not heap:
                    return intervals
                intervals += max(0,n-size+1)
                heap.extend(current)
                heapq.heapify(heap)
                size, current = 0, []
            
            
