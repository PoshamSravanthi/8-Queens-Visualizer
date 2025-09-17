import pygame
import sys

# Board size
N = 8
SQUARE_SIZE = 60
WIDTH = HEIGHT = N * SQUARE_SIZE

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
QUEEN_COLOR = (200, 0, 0)  # red Q

def draw_board(screen, board):
    for row in range(N):
        for col in range(N):
            # Draw squares
            color = WHITE if (row + col) % 2 == 0 else BLACK
            pygame.draw.rect(screen, color, (col*SQUARE_SIZE, row*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

            # Draw the queen as a "Q"
            if board[row] == col:
                font = pygame.font.SysFont(None, SQUARE_SIZE)  # default font
                text = font.render("Q", True, QUEEN_COLOR)
                text_rect = text.get_rect(center=(col*SQUARE_SIZE + SQUARE_SIZE//2, row*SQUARE_SIZE + SQUARE_SIZE//2))
                screen.blit(text, text_rect)

def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or \
           board[i] - i == col - row or \
           board[i] + i == col + row:
            return False
    return True

def solve(board, row, solutions):
    if row == N:
        solutions.append(board[:])
        return
    for col in range(N):
        if is_safe(board, row, col):
            board[row] = col
            solve(board, row+1, solutions)
            board[row] = -1

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("8 Queens Visualizer - Q")

    board = [-1]*N
    solutions = []
    solve(board, 0, solutions)

    index = 0
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:  # next solution
                    index = (index + 1) % len(solutions)
                if event.key == pygame.K_LEFT:   # previous solution
                    index = (index - 1) % len(solutions)

        screen.fill(WHITE)
        draw_board(screen, solutions[index])
        pygame.display.flip()
        clock.tick(30)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
