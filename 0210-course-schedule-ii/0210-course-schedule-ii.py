class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        unlocks, needed = defaultdict(list), defaultdict(int)
        for a, b in prerequisites:
            unlocks[b].append(a)
            needed[a] += 1
        start_options = deque([i for i in range(numCourses) if needed[i] == 0])
        ordering = []
        while start_options:
            curr = start_options.popleft()
            ordering.append(curr)
            for neighbor in unlocks[curr]:
                needed[neighbor] -= 1
                if needed[neighbor] == 0:
                    start_options.append(neighbor)
        return ordering if len(ordering) == numCourses else []

