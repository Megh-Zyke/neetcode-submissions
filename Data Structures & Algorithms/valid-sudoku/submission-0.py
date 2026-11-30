
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # need to check for the following, up to down, sideways, then in a box 
        #checking up to down
        shape = 9
        result_top_down = [[0] * 9 for _ in range(9)]

        for i in range(shape):
            for j in range(shape):
                if board[i][j] == ".":
                    continue
                num = int(board[i][j]) - 1
                result_top_down[i][num] += 1
                if result_top_down[i][num] > 1:
                    return False
        
        results_side = [[0] * 9 for _ in range(9)]
        for i in range(shape):
            for j in range(shape):
                if board[j][i] == ".":
                    continue
                num = int(board[j][i]) - 1
                results_side[i][num] += 1
                if results_side[i][num] > 1:
                    return False

        
        results_box = [[0]*9 for _ in range(9)]

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                num = int(board[i][j]) - 1
                box_index = (i // 3) * 3 + (j // 3)
                results_box[box_index][num] += 1
                if results_box[box_index][num] > 1:
                    return False

        return True
