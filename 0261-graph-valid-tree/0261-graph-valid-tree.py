class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        if len(edges) != n-1:
            return False
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = {0}
        stack = [(0,-1)]
        while stack:
            curr, prev = stack.pop()
            for neighbor in adj[curr]:
                if neighbor == prev:
                    continue
                if neighbor in visited:
                    return False
                visited.add(neighbor)
                stack.append((neighbor, curr))
        return len(visited) == n
