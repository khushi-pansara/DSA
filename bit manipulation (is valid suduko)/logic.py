def is_valid_sudoku(board):
    for i in range(9):
        row = [x for x in board[i] if x != '.']
        col = [board[j][i] for j in range(9) if board[j][i] != '.']
        if len(row) != len(set(row)) or len(col) != len(set(col)):
            return False
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            box = [board[i][j] for i in range(r, r+3)
                   for j in range(c, c+3) if board[i][j] != '.']
            if len(box) != len(set(box)):
                return False
    return True
if __name__ == "__main__":
    board = [input().split() for _ in range(9)]
    print(is_valid_sudoku(board))