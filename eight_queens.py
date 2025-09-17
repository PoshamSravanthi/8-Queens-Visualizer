import sys

N = 8

def print_board(board):
    for row in range(N):
        line = ""
        for col in range(N):
            if board[row] == col:
                line += "Q "
            else:
                line += ". "
        print(line)
    print("\n")

def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or \
           board[i] - i == col - row or \
           board[i] + i == col + row:
            return False
    return True

def solve(board, row, step_mode=False):
    if row == N:
        print("Solution:")
        print_board(board)
        if step_mode:
            input("Press Enter for next solution...")
        return

    for col in range(N):
        if is_safe(board, row, col):
            board[row] = col
            solve(board, row + 1, step_mode)
            board[row] = -1

if __name__ == "__main__":
    step_mode = "--step" in sys.argv
    board = [-1] * N
    solve(board, 0, step_mode)
