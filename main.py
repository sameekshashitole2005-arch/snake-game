import pygame
import random
import time

# ---------------- INITIALIZE ----------------
pygame.init()

WIDTH, HEIGHT = 600, 400
BLOCK = 20
SPEED = 7

window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24)

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
GRAY = (40, 40, 40)

# ---------------- TEXT ----------------
def show_text(text, x, y, color=WHITE):
    img = font.render(text, True, color)
    window.blit(img, (x, y))

# ---------------- GAME ----------------
def game():
    x = WIDTH // 2
    y = HEIGHT // 2
    dx = BLOCK
    dy = 0

    snake = [(x, y)]
    length = 3

    food_x = random.randrange(BLOCK, WIDTH - BLOCK, BLOCK)
    food_y = random.randrange(BLOCK, HEIGHT - BLOCK, BLOCK)

    score = 0
    start_time = time.time()

    running = True
    while running:
        window.fill(BLACK)

        # ---- WALLS ----
        pygame.draw.rect(window, GRAY, (0, 0, WIDTH, BLOCK))
        pygame.draw.rect(window, GRAY, (0, HEIGHT - BLOCK, WIDTH, BLOCK))
        pygame.draw.rect(window, GRAY, (0, 0, BLOCK, HEIGHT))
        pygame.draw.rect(window, GRAY, (WIDTH - BLOCK, 0, BLOCK, HEIGHT))

        # ---- EVENTS ----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and dy == 0:
                    dx, dy = 0, -BLOCK
                elif event.key == pygame.K_DOWN and dy == 0:
                    dx, dy = 0, BLOCK
                elif event.key == pygame.K_LEFT and dx == 0:
                    dx, dy = -BLOCK, 0
                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx, dy = BLOCK, 0

        # ---- MOVE SNAKE ----
        x += dx
        y += dy
        head = (x, y)
        snake.append(head)

        if len(snake) > length:
            snake.pop(0)

        # ---- COLLISION ----
        if (
            x < BLOCK or x >= WIDTH - BLOCK or
            y < BLOCK or y >= HEIGHT - BLOCK or
            head in snake[:-1]
        ):
            running = False

        # ---- FOOD ----
        if x == food_x and y == food_y:
            length += 1
            score += 1
            food_x = random.randrange(BLOCK, WIDTH - BLOCK, BLOCK)
            food_y = random.randrange(BLOCK, HEIGHT - BLOCK, BLOCK)

        pygame.draw.rect(window, RED, (food_x, food_y, BLOCK, BLOCK))

        # ---- DRAW SNAKE ----
        for i, part in enumerate(snake):
            color = DARK_GREEN if i == len(snake) - 1 else GREEN
            pygame.draw.rect(window, color, (part[0], part[1], BLOCK, BLOCK))

        # ---- UI ----
        elapsed = int(time.time() - start_time)
        show_text(f"Score: {score}", 10, 10)
        show_text(f"Time: {elapsed}s", 10, 40)

        pygame.display.update()
        clock.tick(SPEED)

    game_over(score)

# ---------------- GAME OVER ----------------
def game_over(score):
    window.fill(BLACK)
    show_text("GAME OVER", WIDTH // 2 - 80, HEIGHT // 2 - 40, RED)
    show_text(f"Final Score: {score}", WIDTH // 2 - 90, HEIGHT // 2)
    show_text("Press ESC to Exit", WIDTH // 2 - 100, HEIGHT // 2 + 40)
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                pygame.quit()
                quit()

# ---------------- RUN ----------------
game()
