import argparse
import pygame
from eight_queens import solve_n_queens

CELL = 60
MARGIN = 20

def draw_board(screen, cols):
    n = len(cols)
    screen.fill((240, 240, 240))
    for r in range(n):
        for c in range(n):
            rect = pygame.Rect(MARGIN + c * CELL, MARGIN + r * CELL, CELL, CELL)
            if (r + c) % 2 == 0:
                pygame.draw.rect(screen, (255, 255, 255), rect)
            else:
                pygame.draw.rect(screen, (200, 200, 200), rect)
    for r, c in enumerate(cols):
        if c >= 0:
            center = (MARGIN + c * CELL + CELL // 2, MARGIN + r * CELL + CELL // 2)
            pygame.draw.circle(screen, (180, 0, 0), center, CELL // 3)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=8)
    parser.add_argument('--index', type=int, default=0)
    args = parser.parse_args()

    solutions = solve_n_queens(args.n)
    if not solutions:
        print('No solutions found')
        return

    pygame.init()
    n = args.n
    size = (MARGIN * 2 + CELL * n, MARGIN * 2 + CELL * n)
    screen = pygame.display.set_mode(size)
    pygame.display.set_caption('N-Queens Visualizer')

    index = args.index % len(solutions)
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    index = (index + 1) % len(solutions)
                elif event.key == pygame.K_LEFT:
                    index = (index - 1) % len(solutions)
                elif event.key == pygame.K_ESCAPE:
                    running = False

        draw_board(screen, solutions[index])
        font = pygame.font.SysFont(None, 24)
        text = font.render(f'Solution {index} / {len(solutions)-1} — Use ← → to change', True, (10, 10, 10))
        screen.blit(text, (MARGIN, MARGIN + CELL * n + 5))
        pygame.display.flip()
        clock.tick(30)

    pygame.quit()

if __name__ == '__main__':
    main()
