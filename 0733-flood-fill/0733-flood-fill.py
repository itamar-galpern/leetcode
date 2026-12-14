class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        directions = [(-1,0),(1,0),(0,1),(0,-1)]
        original, image[sr][sc] = image[sr][sc], color
        if original == color:
            return image
        stack = [(sr,sc)]
        while stack:
            nx, ny = stack.pop()
            for dx, dy in directions:
                if not (0 <= nx + dx < len(image) and 0 <= ny + dy < len(image[0])):
                    continue
                x, y = nx + dx, ny + dy
                if image[x][y] == original:
                    image[x][y] = color
                    stack.append((x,y))
        return image
            

        