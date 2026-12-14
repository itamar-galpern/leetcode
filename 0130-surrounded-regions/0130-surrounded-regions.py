class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        n, m = len(board), len(board[0])
        start = []
        for i in range(n):
            if board[i][0] == "O":
                start.append((i,0))
            if board[i][m-1] == "O":
                start.append((i,m-1))
        for j in range(1,m):
            if board[0][j] == "O":
                start.append((0,j))
            if board[n-1][j] == "O":
                start.append((n-1,j))
        for x, y in start:
            board[x][y] = "#"

        while start:
            sx, sy = start.pop()
            stack = [(sx,sy)]
            while stack:
                x, y = stack.pop()
                for dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    if not (0 <= nx < n and 0 <= ny < m) or board[nx][ny] != "O":
                        continue
                    stack.append((nx,ny))
                    board[nx][ny] = "#"

        for i in range(n):
            for j in range(m):
                if board[i][j] == "O":
                    board[i][j] = "X"

        for i in range(n):
            for j in range(m):
                if board[i][j] == "#":
                    board[i][j] = "O"        


            
        