class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        next_dir = {(0,1): (1,0), (1,0): (0,-1), (0,-1): (-1,0), (-1,0):(0,1)}
        n, m = len(matrix), len(matrix[0])
        visited = set()
        spiral_order = []
        x, y, dx, dy = 0, 0, 0, 1
        for _ in range(n*m):
            spiral_order.append(matrix[x][y])
            visited.add((x,y))
            nx, ny = x + dx, y + dy
            if not (0 <= nx < n and 0 <= ny < m) or (nx,ny) in visited:
                dx, dy = next_dir[(dx,dy)]
                nx, ny = x + dx, y + dy
            x, y = nx, ny
        return spiral_order
        