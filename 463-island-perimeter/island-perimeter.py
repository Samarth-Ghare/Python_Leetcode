class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        peri = 0
        rows, cols = len(grid), len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    peri += 4
                    if r > 0 and grid[r-1][c] == 1:
                        peri -= 2
                    if c > 0 and grid[r][c-1] == 1:
                        peri -= 2

        return peri