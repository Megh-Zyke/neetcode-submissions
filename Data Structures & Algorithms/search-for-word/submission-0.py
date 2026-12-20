class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        visited = [[False]* cols for _ in range(rows)]

        def dfs(row, col, curr):
            if row < 0 or row >= rows or col < 0 or col >= cols or visited[row][col]:
                return False

            curr = f"{curr}{board[row][col]}"
            if curr == word:
                return True
            if len(curr) >= len(word):
                return False

            visited[row][col] = True
            res = (
                dfs(row + 1, col, curr) or
                dfs(row, col + 1, curr) or
                dfs(row - 1, col, curr) or
                dfs(row, col - 1, curr)
            )
            visited[row][col] = False
            return res

        
        for r in range(rows):
            for c in range(cols):
                if dfs(r,c,""):
                    return True
        return False