class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        max_area = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        rows , cols = len(grid) , len(grid[0])
        def dfs(r,c,area):
            if (r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] ==0) : 
                return 0 
            grid[r][c] = 0
            area = 1
            for dr , dc in directions: 
                area += dfs(r+dr , c +dc ,area)
            return area
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    area = dfs(r,c,0)
                    max_area = max(max_area ,area )
        return max_area