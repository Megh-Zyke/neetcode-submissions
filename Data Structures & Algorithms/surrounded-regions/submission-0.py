class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board:
            return 

        queue = deque()
        rows = len(board)
        cols = len(board[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for i in range(rows):
            for j in range(cols):
                if (i ==0 or i == rows -1 or j == 0 or j == cols-1 ) and board[i][j] == "O":
                    queue.append((i,j))
        
        while queue: 
            r,c = queue.popleft()
            if board[r][c] == "O":
                board[r][c] = "T"
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        queue.append((nr, nc))
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"

 
